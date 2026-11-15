"""Opt-in bounded public HTTPS text adapter; no restriction bypass or publication."""
from __future__ import annotations
import argparse
import hashlib
import http.client
import ipaddress
import importlib.util
import json
import re
import socket
import ssl
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit
from html.parser import HTMLParser

SCHEMA_VERSION = "0.1.0"
MAX_BYTES = 1_000_000
TIMEOUT = 8
HOST = re.compile(r"(?=.{1,253}$)(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z](?:[a-z0-9-]{0,61}[a-z0-9])?$")
SOURCE_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}\Z")
PLATFORMS = {
    "wechat": ("weixin.qq.com", "wechat.com"),
    "xiaohongshu": ("xiaohongshu.com", "xhslink.com", "rednote.com"),
    "douyin": ("douyin.com", "iesdouyin.com", "douyinvod.com"),
}

class IntakeError(ValueError):
    pass

class HTTPStatusError(IntakeError):
    def __init__(self, status, location=None, host=None):
        self.status = status
        self.redirect_class = redirect_class(location, host) if status in (301,302,303,307,308) else None
        super().__init__("non-200 response; no redirect or authentication retry")

def redirect_class(location, host):
    """Classify only; never resolve, follow or persist the Location value."""
    if not isinstance(location,str) or not location:
        return "missing"
    if len(location)>2048 or not location.isascii() or any(ord(c)<33 or ord(c)==127 for c in location) or "\\" in location:
        return "unsafe"
    try:
        p=urlsplit(location)
        if p.username or p.password or (p.scheme and p.scheme!="https") or p.port not in (None,443):
            return "unsafe"
        if p.netloc and (not host or p.hostname!=host):
            return "cross-host"
        if not p.netloc and (p.scheme or not p.path.startswith("/") or p.path.startswith("//")):
            return "unsafe"
        path=p.path.lower()
        if any(x in path for x in ("verify","captcha","challenge","login","auth")):
            return "access-check"
        if p.path=="/s" or p.path.startswith("/s/"):
            return "article-candidate"
        return "other"
    except ValueError:
        return "unsafe"

# Only our own fixed validation messages may become diagnostics; never expose
# an arbitrary transport exception, URL, response body or credentials.
BLOCK_CODES = {
    "non-public DNS answer blocked": "dns-non-public",
    "unsupported address family": "dns-family",
    "no usable public DNS answer": "dns-empty",
    "non-200 response; no redirect or authentication retry": "http-non-200",
    "compressed content blocked": "response-compressed",
    "unsupported response media": "response-media",
    "ambiguous response length": "response-length",
    "response too large": "response-size",
    "bounded HTML response required": "wechat-response-format",
    "platform verification/deletion page": "wechat-access-page",
    "missing, duplicate or malformed article container": "wechat-container",
    "article container contains no text": "wechat-empty",
    "upstream candidate text comparison mismatch": "wechat-upstream-mismatch",
}

def block_reason(exc):
    if isinstance(exc, HTTPStatusError) and type(exc.status) is int and 100 <= exc.status <= 599:
        code = "http-status-" + str(exc.status)
        if exc.redirect_class:
            code += "; redirect-" + exc.redirect_class
    elif isinstance(exc, IntakeError):
        code = BLOCK_CODES.get(str(exc), "validation-rejected")
    elif isinstance(exc, ssl.SSLError):
        code = "tls-error"
    elif isinstance(exc, socket.gaierror):
        code = "dns-error"
    elif isinstance(exc, TimeoutError):
        code = "network-timeout"
    elif isinstance(exc, UnicodeError):
        code = "text-decoding"
    else:
        code = "transport-or-parser-error"
    return "transport or extraction blocked: " + code

def require(ok, msg):
    if not ok:
        raise IntakeError(msg)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def platform(host):
    for name, domains in PLATFORMS.items():
        if any(host == d or host.endswith("." + d) for d in domains):
            return name
    return "public-web"

def normalize(url, allowed_hosts):
    require(isinstance(url,str) and 0 < len(url) <= 2048 and url.isascii()
            and not any(ord(c) < 33 or ord(c) == 127 for c in url) and "\\" not in url,
            "invalid URL")
    try:
        parsed = urlsplit(url)
        host = parsed.hostname or ""
        require(parsed.scheme == "https" and not parsed.username and not parsed.password
                and parsed.netloc.lower() in {host, host + ":443"} and parsed.port in {None,443},
                "only credential-free HTTPS port 443")
    except ValueError as exc:
        raise IntakeError("invalid HTTPS authority") from exc
    require(HOST.fullmatch(host) is not None, "DNS hostname required")
    require(not parsed.query and not parsed.fragment and "?" not in url and "#" not in url,
            "query/fragment excluded in first pilot")
    require(host in allowed_hosts, "host is not explicitly allowed")
    path = parsed.path or "/"
    require(path.startswith("/") and not path.startswith("//"), "invalid request path")
    return host, path

def public_addresses(host, resolver=None):
    resolver = resolver or socket.getaddrinfo
    rows = resolver(host,443,type=socket.SOCK_STREAM,proto=socket.IPPROTO_TCP)
    addresses = []
    for row in rows:
        family, _, _, _, addr = row
        require(family in (socket.AF_INET,socket.AF_INET6), "unsupported address family")
        ip = ipaddress.ip_address(addr[0])
        require(ip.is_global and not ip.is_multicast and not ip.is_reserved
                and not ip.is_loopback and not ip.is_link_local and not ip.is_unspecified
                and not getattr(ip,"ipv4_mapped",None) and not getattr(ip,"scope_id",None),
                "non-public DNS answer blocked")
        if (family,addr) not in addresses:
            addresses.append((family,addr))
    require(addresses, "no usable public DNS answer")
    return addresses

class PinnedHTTPS(http.client.HTTPSConnection):
    def __init__(self, host, family, address):
        super().__init__(host, port=443, timeout=TIMEOUT, context=ssl.create_default_context())
        self.family = family
        self.address = address
    def connect(self):
        # Connect directly to the checked numeric address. TLS authenticates the original hostname.
        raw = socket.socket(self.family,socket.SOCK_STREAM)
        try:
            raw.settimeout(self.timeout)
            raw.connect(self.address)
            self.sock = self._context.wrap_socket(raw,server_hostname=self.host)
        except BaseException:
            raw.close()
            raise

def https_transport(host,path):
    family, address = public_addresses(host)[0]
    conn = PinnedHTTPS(host,family,address)
    try:
        conn.request("GET",path,headers={"Accept":"text/plain, text/html, text/markdown",
                                         "Accept-Encoding":"identity","User-Agent":"ZHUL-Knowledge-Pilot/0.1",
                                         "Connection":"close"})
        response = conn.getresponse()
        # No redirects, proxies, auth, cookies, JS or external resource loading.
        if response.status != 200:
            raise HTTPStatusError(response.status, response.getheader("Location") if response.status in (301,302,303,307,308) else None, host)
        require(response.getheader("Content-Encoding","identity").lower()=="identity","compressed content blocked")
        ctype=response.getheader("Content-Type","")
        media=ctype.split(";",1)[0].strip().lower()
        require(media in {"text/plain","text/html","text/markdown"},"unsupported response media")
        lengths=response.headers.get_all("Content-Length") or []
        require(len(lengths)<=1,"ambiguous response length")
        if lengths:
            require(lengths[0].isdigit() and int(lengths[0])<=MAX_BYTES,"response too large")
        data=response.read(MAX_BYTES+1)
        require(len(data)<=MAX_BYTES,"response too large")
        return media,data
    finally:
        conn.close()

class VisibleText(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip=0
        self.parts=[]
    def handle_starttag(self,tag,attrs):
        if tag in {"script","style","noscript","template"}:
            self.skip+=1
        elif not self.skip and tag in {"p","div","br","h1","h2","h3","li","tr","section","article"}:
            self.parts.append("\n")
    def handle_endtag(self,tag):
        if self.skip and tag in {"script","style","noscript","template"}:
            self.skip-=1
    def handle_data(self,data):
        if not self.skip:
            self.parts.append(data)

def parse(media,data):
    require(isinstance(data,bytes) and len(data)<=MAX_BYTES,"invalid or oversized payload")
    require(media in {"text/plain","text/html","text/markdown"},"unsupported response media")
    text=data.decode("utf-8-sig")
    if media=="text/html":
        p=VisibleText()
        p.feed(text)
        text="".join(p.parts)
    text=text.strip()
    require(text,"no readable text")
    return text


WECHAT_HOST = "mp.weixin.qq.com"
WECHAT_PATH = re.compile(r"/s/[A-Za-z0-9_-]{1,128}\Z")
WECHAT_COVERAGE = "WeChat article container text only; not rendered or independently verified"

class WeChatText(HTMLParser):
    """Conservative text-only extraction from a single well-formed article container."""
    void = frozenset("area base br col embed hr img input link meta param source track wbr".split())
    excluded = frozenset("script style template noscript iframe object svg canvas form button select textarea video audio mpvoice mpvideo".split())
    blocks = frozenset("p div section article h1 h2 h3 h4 h5 h6 li blockquote pre tr br hr".split())
    deny = ("环境异常", "请完成验证", "访问过于频繁", "该内容已被发布者删除",
            "此内容因违规无法查看", "security verification", "captcha")

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root_count = 0
        self.stack = []
        self.outside_skip = []
        self.parts = []
        self.outside = []
        self.bad = False

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if not self.stack:
            if self.outside_skip:
                if tag in self.excluded and tag not in self.void:
                    self.outside_skip.append(tag)
                return
            if tag in self.excluded:
                self.outside_skip.append(tag)
                return
            if attr.get("id") == "js_content":
                if tag not in {"div", "section", "article"}:
                    self.bad = True
                    return
                self.root_count += 1
                self.stack.append((tag, False))
            return
        if attr.get("id") == "js_content":
            self.bad = True
        suppressed = self.stack[-1][1] or tag in self.excluded or "hidden" in attr
        if tag in self.blocks and not suppressed:
            self.parts.append("\n")
        if tag not in self.void:
            self.stack.append((tag, suppressed))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in self.void:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag in self.void:
            return
        if self.stack:
            if self.stack[-1][0] != tag:
                self.bad = True
                return
            _, suppressed = self.stack.pop()
            if tag in self.blocks and not suppressed:
                self.parts.append("\n")
        elif self.outside_skip and self.outside_skip[-1] == tag:
            self.outside_skip.pop()

    def handle_data(self, data):
        if self.stack:
            if not self.stack[-1][1]:
                self.parts.append(data)
        elif not self.outside_skip:
            self.outside.append(data)

    def result(self):
        outside = " ".join(self.outside).casefold()
        require(not any(marker in outside for marker in self.deny),
                "platform verification/deletion page")
        require(self.root_count == 1 and not self.stack and not self.bad,
                "missing, duplicate or malformed article container")
        text = "\n".join(line for line in (" ".join(line.split()) for line in "".join(self.parts).splitlines()) if line)
        require(bool(text), "article container contains no text")
        return text

def parse_wechat_baseline(media, data):
    """Prior parser retained for offline comparison only, never a live fallback."""
    require(media == "text/html" and isinstance(data, bytes) and len(data) <= MAX_BYTES,
            "bounded HTML response required")
    p = WeChatText()
    p.feed(data.decode("utf-8-sig"))
    p.close()
    return p.result()


def parse_wechat(media, data):
    """Use the pinned adapted upstream extraction only after bounded HTTP 200."""
    require(media == "text/html" and isinstance(data, bytes) and len(data) <= MAX_BYTES,
            "bounded HTML response required")
    spec = importlib.util.spec_from_file_location("zhul_wechat_reader", Path(__file__).with_name("wechat_reader.py"))
    reader = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(reader)
    try:
        article = reader.parse_article(data.decode("utf-8-sig"))
    except reader.ReaderError as exc:
        raise IntakeError(str(exc)) from exc
    # v0.1.0 has no observed metadata contract. Never promote upstream guesses
    # or source statements to title, author, rights or verified facts.
    return article["body"]


def collect(source_id,url,*,allowed_hosts,network_authorized=False,public_scope_confirmed=False,
            transport=None, enable_wechat=False, wechat_parser=None):
    """Trusted host call. Authorization arguments are supplied by host, never by source text."""
    require(isinstance(source_id,str) and SOURCE_ID.fullmatch(source_id),"invalid source ID")
    require(network_authorized is True and public_scope_confirmed is True,
            "explicit host network and public scope approval required")
    host,path=normalize(url,allowed_hosts)
    route=platform(host)
    require(wechat_parser is None or (route=="wechat" and enable_wechat is True
            and host==WECHAT_HOST and WECHAT_PATH.fullmatch(path)), "candidate requires short WeChat URL")
    now=datetime.now(timezone.utc).isoformat()
    base={"schema_version":SCHEMA_VERSION,"source_id":source_id,"source_type":"url",
          "adapter":route,"locator":url,"observed_at":now,"status":"blocked",
          "coverage":"not-read","source_sha256":None,"text_sha256":None,
          "license":"unknown","author":None,"title":None,
          "read_scope":"public-candidate","derive_authorized":False,
          "publication_draft_authorized":False,"commercial_draft_authorized":False}
    if route!="public-web" and not (route=="wechat" and enable_wechat is True
            and host==WECHAT_HOST and WECHAT_PATH.fullmatch(path)):
        return {**base,"reason":"platform-specific access unverified; use authorized supplied text/media"},None
    try:
        media,data=(transport or https_transport)(host,path)
        text=(wechat_parser or parse_wechat)(media,data) if route=="wechat" else parse(media,data)
    except (IntakeError,OSError,UnicodeError,http.client.HTTPException,ValueError) as exc:
        # No sensitive locator or response body in error message.
        return {**base,"reason":block_reason(exc)},None
    return {**base,"status":"partial","coverage":WECHAT_COVERAGE if route=="wechat" else "supplied HTTPS response text only; not verified article/main content",
            "source_sha256":sha(data),"text_sha256":sha(text.encode("utf-8")),
            "reason":None},text

def main(argv=None, wechat_parser=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("url")
    p.add_argument("--source-id",required=True)
    p.add_argument("--allow-host",action="append",required=True)
    p.add_argument("--authorize-network",action="store_true")
    p.add_argument("--confirm-public-scope",action="store_true")
    p.add_argument("--enable-wechat-article",action="store_true",help="opt in only after platform scope and egress review")
    p.add_argument("--out",type=Path,required=True)
    args=p.parse_args(argv)
    try:
        root = Path(__file__).resolve().parents[2]
        require(not args.out.resolve().is_relative_to(root) and not args.out.exists() and not args.out.is_symlink(), "new output outside engineering repository required")
        record,text=collect(args.source_id,args.url,allowed_hosts=set(args.allow_host),
            network_authorized=args.authorize_network,public_scope_confirmed=args.confirm_public_scope,enable_wechat=args.enable_wechat_article,
            wechat_parser=wechat_parser)
        args.out.mkdir(mode=0o700,parents=False,exist_ok=False)
        with (args.out/"source-record.json").open("x",encoding="utf-8") as f:
            f.write(json.dumps(record,ensure_ascii=False,indent=2)+"\n")
        if text is not None:
            with (args.out/"source-text.txt").open("xb") as f:
                f.write(text.encode("utf-8"))
        print("Partial public-source capture; review required." if text is not None else "Blocked; see local source record.")
        return 0 if text is not None else 2
    except (IntakeError,OSError) as exc:
        print("Blocked: "+type(exc).__name__,file=sys.stderr)
        return 2

if __name__=="__main__":
    raise SystemExit(main())
