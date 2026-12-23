"""Score a generated static site for SEO and GEO readiness, offline.

Input: a directory of built HTML (`dist/`), the site's public origin and,
optionally, a route manifest. Output: a text report on stdout and, with
`--json`, a machine-readable report. Standard library only. The script reads
files under the given directory and writes only the `--json` file; it opens no
network connection and starts no process.

The two scores describe what the files contain. They do not predict ranking,
traffic or whether an AI system will cite the site. The rubric and its limits
are in ../references/scoring-rubric.md.
"""
import argparse
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit

RUBRIC_VERSION = "0.8.0"
BLOCKER, MAJOR, MINOR = "blocker", "major", "minor"
PAGE_DEDUCTION = {MAJOR: 8, MINOR: 2}
SITE_DEDUCTION = {BLOCKER: 15, MAJOR: 5, MINOR: 1}
BLOCKER_CAP = 50
EMPTY_WORDS = 30      # below this the raw HTML carries no real content
THIN_WORDS = 150      # below this a page is too short to answer a buyer's question
SHINGLE = 8           # words per window when comparing two pages
TWIN_SHARE = 0.8      # share of a page's windows found on another page that makes it a near-duplicate
COPY_SHARE = 0.95     # at this share the page has no content of its own
CONTACT_SLUGS = ("contact", "contact-us", "inquiry", "enquiry", "quote", "request-a-quote", "get-a-quote", "rfq")
IMAGE_SIGNATURES = {  # leading bytes that identify each format; a file named .png holding text is not an image
    ".png": (b"\x89PNG",), ".jpg": (b"\xff\xd8\xff",), ".jpeg": (b"\xff\xd8\xff",), ".gif": (b"GIF8",),
    ".webp": (b"RIFF",), ".svg": (b"<svg", b"<?xml", b"\xef\xbb\xbf<"), ".avif": (b"ftyp",), ".ico": (b"\x00\x00\x01\x00",),
}
INQUIRY_LINK = re.compile(r"contact|inquiry|enquiry|quote|rfq|mailto:", re.I)
AI_SEARCH_BOTS = ("oai-searchbot", "claude-searchbot", "perplexitybot", "chatgpt-user", "claude-user")
AI_TRAINING_BOTS = ("gptbot", "claudebot", "ccbot", "google-extended", "bytespider")
ORG_TYPES = {"Organization", "Corporation", "LocalBusiness", "Manufacturer"}
SKIP_TEXT = {"script", "style", "noscript", "template", "svg"}
CHROME = {"nav", "header", "footer", "aside"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
CJK = re.compile(r"[぀-ヿ㐀-鿿가-힯]")
WORD = re.compile(r"[A-Za-z0-9À-ɏЀ-ӿ]+(?:[.,'\-][A-Za-z0-9À-ɏЀ-ӿ]+)*")
TOKEN = re.compile(WORD.pattern + "|" + CJK.pattern)
# A run of text up to and including its closing punctuation, or the unpunctuated remainder: table cells and
# list items seldom end in a full stop and are content all the same.
SENTENCE = re.compile(r"[^.!?\u3002\uff01\uff1f]+[.!?\u3002\uff01\uff1f]*")
PLACEHOLDER = re.compile(r"\[\[?\s*TODO\b[^\]]*\]\]?", re.I)
RESERVED_TLDS = (".test", ".example", ".invalid", ".localhost")
FACT = re.compile(r"\d+(?:[.,]\d+)?\s?(?:%|[A-Za-z°µΩ]{1,6}\b)")


def half_up(value):
    """Round halves upward. Python's round() sends 92.5 to 92 and 87.5 to 88, which a reader checking by hand cannot follow."""
    return int(value + 0.5)


def word_count(text):
    """Words for spaced scripts; CJK characters count individually."""
    return len(WORD.findall(CJK.sub(" ", text))) + len(CJK.findall(text))


def distinct_text(text):
    """Text with repeated sentences removed, and how often the most repeated one occurs.

    Padding a page with one sentence many times must not count as content.
    """
    seen, kept, worst = {}, [], 1
    for sentence in SENTENCE.findall(text) or [text]:
        key = " ".join(sentence.lower().split())
        seen[key] = seen.get(key, 0) + 1
        if seen[key] == 1:
            kept.append(sentence)
        elif word_count(sentence) >= 5:
            worst = max(worst, seen[key])
    return " ".join(kept), worst


def shingles(text):
    """Overlapping word windows, used to compare the main content of two pages."""
    tokens = [t.lower() for t in TOKEN.findall(text)]
    return {tuple(tokens[i:i + SHINGLE]) for i in range(len(tokens) - SHINGLE + 1)}


def robots_blocks(robots, bots):
    """Named crawlers whose own robots.txt group disallows the whole site."""
    blocked, agents, rules = [], [], []

    def close():
        if any(r == "/" for r in rules):
            blocked.extend(a for a in agents if a in bots)

    for line in (robots or "").splitlines():
        field, _, value = line.split("#")[0].partition(":")
        field, value = field.strip().lower(), value.strip().lower()
        if field == "user-agent":
            if rules:
                close()
                agents, rules = [], []
            agents.append(value)
        elif field == "disallow" and agents:
            rules.append(value)
    close()
    return sorted(set(blocked))


class Page(HTMLParser):
    """Collects the signals the rubric needs from one HTML document."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lang = None
        self.title = ""
        self.meta = {}
        self.canonicals = []
        self.hreflang = []
        self.h1 = []
        self.subheadings = 0
        self.lists = 0
        self.tables = 0
        self.links = []
        self.body_links = []
        self.images = []
        self.forms = []
        self.jsonld_raw = []
        self.first_paragraph = None
        self.has_viewport = False
        self._stack = []
        self._main_text = []
        self._capture = None
        self._buffer = []
        self._form = None

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        if tag == "html":
            self.lang = a.get("lang") or None
        elif tag == "meta":
            key = (a.get("name") or a.get("property") or "").lower()
            if key:
                self.meta[key] = a.get("content", "").strip()
            self.has_viewport = self.has_viewport or key == "viewport"
        elif tag == "link":
            rel = a.get("rel", "").lower().split()
            if "canonical" in rel:
                self.canonicals.append(a.get("href", "").strip())
            if "alternate" in rel and a.get("hreflang"):
                self.hreflang.append((a["hreflang"], a.get("href", "").strip()))
        elif tag == "a" and a.get("href"):
            self.links.append(a["href"].strip())
            if not self._in(CHROME):
                self.body_links.append(a["href"].strip())
        elif tag == "img":
            self.images.append(a)
        elif tag == "form":
            self._form = dict(a, submit=False)
            self.forms.append(self._form)
        elif self._form is not None and (
                (tag == "button" and a.get("type", "submit").lower() == "submit")
                or (tag == "input" and a.get("type", "").lower() in ("submit", "image"))):
            self._form["submit"] = True
        elif tag in ("h2", "h3"):
            self.subheadings += 1
        elif tag in ("ul", "ol"):
            self.lists += 1
        elif tag == "table":
            self.tables += 1
        if tag in ("title", "h1", "p") or (tag == "script" and a.get("type", "").lower() == "application/ld+json"):
            if self._capture is None and not (tag == "p" and (self.first_paragraph is not None or self._in(CHROME))):
                self._capture, self._buffer = tag, []
        if tag not in VOID:
            self._stack.append(tag)

    def handle_endtag(self, tag):
        if tag == self._capture:
            text = " ".join("".join(self._buffer).split())
            if tag == "title":
                self.title = text
            elif tag == "h1":
                self.h1.append(text)
            elif tag == "p":
                self.first_paragraph = text if text else None
            else:
                self.jsonld_raw.append("".join(self._buffer))
            self._capture = None
        if tag == "form":
            self._form = None
        if tag in self._stack:
            while self._stack and self._stack.pop() != tag:
                pass

    def handle_data(self, data):
        if self._capture:
            self._buffer.append(data)
        if not self._in(SKIP_TEXT) and not self._in(CHROME) and "body" in self._stack:
            self._main_text.append(data)

    def _in(self, tags):
        return any(t in tags for t in self._stack)

    @property
    def text(self):
        return " ".join(" ".join(self._main_text).split())

    def nodes(self):
        """Flattened JSON-LD nodes; a bare @graph wrapper is not itself a node."""
        out, invalid = [], 0
        for raw in self.jsonld_raw:
            try:
                data = json.loads(raw)
            except ValueError:
                invalid += 1
                continue
            queue = data if isinstance(data, list) else [data]
            while queue:
                node = queue.pop()
                if isinstance(node, dict):
                    queue.extend(node.get("@graph") or [])
                    if "@type" in node:
                        out.append(node)
        return out, invalid


def types_of(node):
    value = node.get("@type")
    return set(value if isinstance(value, list) else [value])


def route_of(root, path):
    rel = path.relative_to(root).as_posix()
    if rel == "index.html":
        return "/"
    return "/" + (rel[: -len("index.html")] if rel.endswith("/index.html") else rel)


def load_routes(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    routes = data.get("routes", data) if isinstance(data, dict) else data
    result = {}
    for item in routes:
        if isinstance(item, str):
            item = {"path": item}
        result[item["path"]] = {"indexable": item.get("indexable", True), "kind": item.get("kind", "")}
    return result


def audit(root, origin, routes=None, profile="b2b-inquiry"):
    root = Path(root).resolve()
    origin = origin.rstrip("/")
    findings = []

    def add(severity, category, where, message):
        findings.append({"severity": severity, "category": category, "where": where, "message": message})

    files = {route_of(root, p): p for p in sorted(root.rglob("*.html")) if p.name != "404.html"}
    declared = routes is not None
    if not declared:
        routes = {r: {"indexable": True, "kind": ""} for r in files}
    for route in sorted(set(routes) - set(files)):
        add(BLOCKER, "indexability", route, "Route is in the manifest but has no HTML file.")
    for route in sorted(set(files) - set(routes)):
        add(MAJOR, "indexability", route, "HTML file is not declared in the route manifest.")

    pages = {}
    for route, path in files.items():
        if route not in routes:
            continue
        parser = Page()
        parser.feed(path.read_text(encoding="utf-8", errors="replace"))
        parser.close()
        nodes, invalid = parser.nodes()
        robots = parser.meta.get("robots", "").lower()
        placeholders = len(PLACEHOLDER.findall(parser.text))
        text, repeats = distinct_text(PLACEHOLDER.sub(" ", parser.text))
        noindex = "noindex" in robots
        pages[route] = {
            "p": parser, "nodes": nodes, "invalid_jsonld": invalid, "words": word_count(text), "shingles": shingles(text), "twin": None, "repeats": repeats, "placeholders": placeholders,
            # Without a manifest the page's own noindex is the only statement of intent.
            "noindex": noindex, "indexable": routes[route]["indexable"] if declared else not noindex,
            "kind": routes[route]["kind"],
        }

    def exists(target):
        path = urlsplit(target).path or "/"
        if path in files or path.rstrip("/") + "/" in files:
            return True
        candidate = root / path.lstrip("/")
        return candidate.is_file()

    def broken_file(target):
        """True for a same-site file reference that is missing, empty or not the image its name claims.

        Off-site references are not checked."""
        if not (target.startswith(origin + "/")):
            return False
        candidate = root / urlsplit(target).path.lstrip("/")
        if not candidate.is_file() or candidate.stat().st_size == 0:
            return True
        signatures = IMAGE_SIGNATURES.get(candidate.suffix.lower())
        if not signatures:
            return False
        with candidate.open("rb") as handle:
            head = handle.read(16)
        return not any(sig in head[:12] if sig == b"ftyp" else head.lstrip().startswith(sig) for sig in signatures)

    indexable = {r: d for r, d in pages.items() if d["indexable"]}
    # Two pages with the same main content answer one question between them.
    # Which of the two is the original cannot be told from the files, so both are reported.
    for route, d in indexable.items():
        if d["words"] < EMPTY_WORDS or not d["shingles"]:
            continue
        share, other = max(((len(d["shingles"] & o["shingles"]) / len(d["shingles"]), r) for r, o in indexable.items() if r != route), default=(0, None))
        if share >= TWIN_SHARE:
            d["twin"] = (other, round(share * 100))
    page_scores = {}
    for route, d in pages.items():
        p = d["p"]
        url = origin + route
        if d["indexable"] and d["noindex"]:
            add(BLOCKER, "indexability", route, "Page is meant to be indexed but carries noindex.")
        if not d["indexable"] and not d["noindex"]:
            add(MAJOR, "indexability", route, "Page is marked non-indexable in the manifest but has no noindex.")
        if not d["indexable"]:
            continue
        if d["placeholders"]:
            add(BLOCKER, "content", route, f"{d['placeholders']} visible TODO placeholder(s). A buyer would read them; the page is not ready to publish.")
        if d["twin"]:
            # A page that is all but identical to another has nothing of its own to index.
            add(BLOCKER if d["twin"][1] >= COPY_SHARE * 100 else MAJOR, "content", route,
                f"{d['twin'][1]}% of the main content also appears on {d['twin'][0]}. Each indexable page needs content of its own.")
        if d["repeats"] >= 3:
            add(MAJOR, "content", route, f"One sentence is repeated {d['repeats']} times. Repeated text is not counted as content.")
        if d["words"] < EMPTY_WORDS:
            add(BLOCKER, "content", route, f"Only {d['words']} words in the raw HTML. Content that arrives by script is invisible to most crawlers.")
        elif d["words"] < THIN_WORDS:
            add(MINOR, "content", route, f"{d['words']} words of main content; under {THIN_WORDS} rarely answers a buyer's question.")
        if not p.title:
            add(BLOCKER, "metadata", route, "No <title>.")
        elif not 15 <= len(p.title) <= 70:
            add(MINOR, "metadata", route, f"Title is {len(p.title)} characters; aim for 15 to 70.")
        description = p.meta.get("description", "")
        if not description:
            add(MAJOR, "metadata", route, "No meta description.")
        elif not 50 <= len(description) <= 170:
            add(MINOR, "metadata", route, f"Meta description is {len(description)} characters; aim for 50 to 170.")
        if len(p.canonicals) != 1:
            add(MAJOR, "indexability", route, f"{len(p.canonicals)} canonical links; exactly one is expected.")
        elif p.canonicals[0] != url:
            severity = BLOCKER if urlsplit(p.canonicals[0]).path != route else MAJOR
            add(severity, "indexability", route, f"Canonical is {p.canonicals[0]!r}; expected {url!r}.")
        if len(p.h1) != 1:
            add(MAJOR, "structure", route, f"{len(p.h1)} <h1> elements; exactly one is expected.")
        if not p.lang:
            add(MAJOR, "i18n", route, "No lang attribute on <html>.")
        if not p.has_viewport:
            add(MAJOR, "structure", route, "No viewport meta tag.")
        if not all(p.meta.get(k) for k in ("og:title", "og:description", "og:image")):
            add(MINOR, "metadata", route, "Open Graph title, description or image is missing.")
        if p.meta.get("og:image") and broken_file(urljoin(url, p.meta["og:image"])):
            add(MAJOR, "metadata", route, f"og:image {p.meta['og:image']!r} is missing, empty or not an image file. Leave the tag out until there is a real image.")
        if d["invalid_jsonld"]:
            add(MAJOR, "structured-data", route, "A JSON-LD block is not valid JSON.")
        if not d["nodes"]:
            add(MINOR, "structured-data", route, "No JSON-LD. Structured data is not required for indexing; it helps a page qualify for rich results.")
        elif route != "/":
            crumbs = [n for n in d["nodes"] if "BreadcrumbList" in types_of(n)]
            if not crumbs:
                add(MINOR, "structured-data", route, "No BreadcrumbList.")
            elif not any(n.get("itemListElement") for n in crumbs):
                add(MINOR, "structured-data", route, "BreadcrumbList has no items.")
        missing_alt = [i for i in p.images if not i.get("alt", "").strip()]
        if missing_alt:
            add(MAJOR, "images", route, f"{len(missing_alt)} of {len(p.images)} images have no alt text.")
        broken = sorted({i["src"] for i in p.images if i.get("src") and broken_file(urljoin(url, i["src"]))})
        if broken:
            add(MAJOR, "images", route, f"{len(broken)} image file(s) are missing, empty or not image files: {', '.join(broken)}.")
        if any(not (i.get("width") and i.get("height")) for i in p.images):
            add(MINOR, "images", route, "An image has no width and height.")
        for href in p.links:
            if href.startswith("#") and len(href) > 1 and href[1] in "/!":
                add(MAJOR, "links", route, f"Hash route {href!r} is not a crawlable URL.")
            target = urljoin(url, href)
            if target.startswith(origin + "/") or target == origin:
                if not exists(target[len(origin):].split("#")[0].split("?")[0] or "/"):
                    add(MAJOR, "links", route, f"Internal link {href!r} has no target file.")
        for lang, href in p.hreflang:
            if href.startswith(origin) and not exists(href[len(origin):] or "/"):
                add(MAJOR, "i18n", route, f"hreflang {lang!r} points to a page that does not exist.")
        own = [f for f in findings if f["where"] == route]
        score = 100 - sum(PAGE_DEDUCTION.get(f["severity"], 0) for f in own)
        if any(f["severity"] == BLOCKER for f in own):
            score = min(score, BLOCKER_CAP)
        page_scores[route] = max(0, score)

    marker = len(findings)
    for field, label in (("title", "title"), ("description", "meta description")):
        seen = {}
        for route, d in indexable.items():
            value = d["p"].title if field == "title" else d["p"].meta.get("description", "")
            if value:
                seen.setdefault(value, []).append(route)
        for value, group in seen.items():
            if len(group) > 1:
                add(MAJOR, "metadata", "site", f"{len(group)} pages share one {label}: {', '.join(sorted(group))}.")

    robots_path, sitemap_path = root / "robots.txt", root / "sitemap.xml"
    robots = robots_path.read_text(encoding="utf-8", errors="replace").lower() if robots_path.is_file() else None
    if robots is None:
        add(MINOR, "indexability", "site", "No robots.txt. Crawlers treat that as allow-all; the site states no crawler policy.")
    elif "sitemap:" not in robots:
        add(MINOR, "indexability", "site", "robots.txt has no Sitemap line.")
    if not sitemap_path.is_file():
        add(MINOR, "indexability", "site", "No sitemap.xml. A small, well-linked site can be discovered without one; a sitemap makes discovery more reliable.")
    else:
        sitemap = sitemap_path.read_text(encoding="utf-8", errors="replace")
        locs = set(re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", sitemap))
        if "http://www.sitemaps.org/schemas/sitemap/0.9" not in sitemap:
            add(MINOR, "indexability", "site", "sitemap.xml does not declare the sitemap namespace.")
        expected = {origin + r for r in indexable}
        if locs - expected:
            add(MAJOR, "indexability", "site", f"sitemap.xml lists {len(locs - expected)} URL(s) that are not indexable pages.")
        if expected - locs:
            add(MAJOR, "indexability", "site", f"sitemap.xml omits {len(expected - locs)} indexable page(s).")
    if not (root / "404.html").is_file():
        add(MINOR, "indexability", "site", "No 404.html; unknown paths may be served as a normal page.")
    elif "<a " not in (root / "404.html").read_text(encoding="utf-8", errors="replace").lower():
        add(MINOR, "indexability", "site", "404.html has no link back into the site.")
    blocked_search = robots_blocks(robots, AI_SEARCH_BOTS)
    if blocked_search:
        add(MINOR, "geo", "site", f"robots.txt blocks AI search crawler(s) {', '.join(blocked_search)}; those services cannot read the site. This is the owner's decision.")

    site_findings = findings[marker:] + [f for f in findings[:marker] if f["where"] not in page_scores]
    penalty = sum(SITE_DEDUCTION[f["severity"]] for f in site_findings)
    average = sum(page_scores.values()) / len(page_scores) if page_scores else 0
    seo = max(0, half_up(average - penalty))
    # A blocked homepage is not averaged away by the other pages: it is the
    # entry point every crawler and buyer reaches first.
    home_blocked = any(f["severity"] == BLOCKER and f["where"] == "/" for f in findings)
    seo_capped = not page_scores or home_blocked or any(f["severity"] == BLOCKER for f in site_findings)
    if seo_capped:
        seo = min(seo, BLOCKER_CAP)

    geo_rows = []
    count = len(indexable) or 1
    home = pages.get("/")

    def row(name, maximum, points, basis):
        geo_rows.append({"category": name, "max": maximum, "points": half_up(points), "basis": basis})

    search = [b for b in AI_SEARCH_BOTS if robots and b in robots]
    training = [b for b in AI_TRAINING_BOTS if robots and b in robots]
    row("AI crawler policy", 15, 9 * bool(search) + 6 * bool(training),
        f"robots.txt names {len(search)} AI search and {len(training)} AI training crawler(s)")
    # A near-duplicate page adds nothing an AI system could quote that its twin does not already offer.
    distinct = {r: d for r, d in indexable.items() if not d["twin"]}
    twins = len(indexable) - len(distinct)
    substantial = [r for r, d in distinct.items() if d["words"] >= THIN_WORDS]
    row("Content present in raw HTML", 25, 25 * len(substantial) / count,
        f"{len(substantial)}/{len(indexable)} indexable pages have at least {THIN_WORDS} words of their own without running scripts"
        + (f"; {twins} near-duplicate page(s) earn nothing in the per-page rows" if twins else ""))
    structured = [r for r, d in distinct.items() if d["p"].subheadings >= 2 and d["p"].lists + d["p"].tables >= 1]
    lead = [r for r, d in distinct.items() if d["p"].first_paragraph and 15 <= word_count(d["p"].first_paragraph) <= 80]
    row("Answer-ready structure", 20, 12 * len(structured) / count + 8 * len(lead) / count,
        f"{len(structured)}/{len(indexable)} pages have two subheadings and a list or table; {len(lead)}/{len(indexable)} open with a 15 to 80 word summary")
    org = next((n for n in (home["nodes"] if home else []) if types_of(n) & ORG_TYPES), None)
    links = org.get("sameAs") if org else None
    host = urlsplit(origin).netloc
    # sameAs is evidence only when it points at a profile on another site.
    # ...and a reserved test domain is not a profile anyone can open.
    same_as = any(urlsplit(u).netloc not in ("", host) and not (urlsplit(u).hostname or "").endswith(RESERVED_TLDS) for u in ([links] if isinstance(links, str) else links or []) if isinstance(u, str))
    about = any(d["kind"] == "about" or r.strip("/").split("/")[-1] in ("about", "about-us") for r, d in indexable.items())
    contact = any(d["kind"] in ("contact", "inquiry") or r.strip("/").split("/")[-1] in CONTACT_SLUGS
                  or any("ContactPage" in types_of(n) for n in d["nodes"]) for r, d in pages.items())
    row("Entity clarity", 20, 8 * bool(org and org.get("name") and org.get("url")) + 4 * same_as + 4 * about + 4 * contact,
        f"homepage organization entity: {'yes' if org else 'no'}; sameAs to a real other site: {'yes' if same_as else 'no'}; about page: {'yes' if about else 'no'}; contact page: {'yes' if contact else 'no'}")
    factual = [r for r, d in distinct.items() if len(FACT.findall(d["p"].text)) >= 3]
    products = {r: d for r, d in indexable.items() if d["kind"] == "product" or any("Product" in types_of(n) for n in d["nodes"])}
    described = [r for r, d in products.items() if any("Product" in types_of(n) and n.get("name") and n.get("description") for n in d["nodes"])]
    product_points = 10 * len(described) / len(products) if products else 0
    row("Specific, checkable facts", 20, 10 * len(factual) / count + product_points,
        f"{len(factual)}/{len(indexable)} pages state at least three figures with units; {len(described)}/{len(products)} product pages have Product markup with a name and description")
    geo = sum(r["points"] for r in geo_rows)
    geo_capped = not home or not home["indexable"] or home["words"] < EMPTY_WORDS
    if geo_capped:
        geo = min(geo, BLOCKER_CAP)

    inquiry = []
    if profile == "b2b-inquiry":
        def check(name, passed, detail):
            inquiry.append({"check": name, "pass": bool(passed), "detail": detail})
        # A link in the shared navigation is on every page; it is not an inquiry route for this product.
        with_route = [r for r, d in products.items() if d["p"].forms or any(INQUIRY_LINK.search(h) for h in d["p"].body_links)]
        check("Every product page offers an inquiry route in its own content", products and len(with_route) == len(products),
              f"{len(with_route)}/{len(products)} product pages have a form or an inquiry link outside the navigation")
        check("A contact or inquiry page exists", contact, "found" if contact else "not found")
        forms = [f for d in pages.values() for f in d["p"].forms]
        if forms:  # a site that takes inquiries by email link has no form to check
            check("Inquiry forms declare where they submit", all(f.get("action") for f in forms), f"{sum(1 for f in forms if f.get('action'))}/{len(forms)} forms have an action")
            check("Inquiry forms can be submitted", all(f["submit"] for f in forms), f"{sum(1 for f in forms if f['submit'])}/{len(forms)} forms have a submit control")
        thanks = [d for r, d in pages.items() if d["kind"] == "thank-you" or "thank" in r]
        check("Thank-you pages are kept out of the index", all(d["noindex"] for d in thanks), f"{len(thanks)} thank-you page(s)")

    order = {BLOCKER: 0, MAJOR: 1, MINOR: 2}
    findings.sort(key=lambda f: (order[f["severity"]], f["where"], f["category"], f["message"]))
    return {
        "tool": "zhul-site-score", "rubric_version": RUBRIC_VERSION, "origin": origin, "profile": profile,
        "route_manifest": declared, "pages_scored": len(page_scores),
        "note": None if page_scores else "No indexable page was scored, so the scores say nothing about page quality.",
        "origin_note": ("The origin uses a reserved test domain; rerun with the real domain before launch."
                        if urlsplit(origin).hostname and (urlsplit(origin).hostname.endswith(RESERVED_TLDS)
                                                          or urlsplit(origin).hostname == "localhost") else None),
        "blockers": sum(1 for f in findings if f["severity"] == BLOCKER),
        # The gate is separate from the scores: one blocker anywhere means not ready, whatever the totals say.
        "ready": not any(f["severity"] == BLOCKER for f in findings) and bool(page_scores),
        "seo": {"score": seo, "page_average": round(average, 1), "site_penalty": penalty,
                "capped": seo_capped, "pages": dict(sorted(page_scores.items()))},
        "geo": {"score": geo, "capped": geo_capped, "rows": geo_rows},
        "inquiry_readiness": inquiry, "findings": findings,
        "not_measured": [
            "Whether the content is accurate, original and useful to a buyer",
            "Whether sections lead with a correct, direct answer",
            "Page speed and Core Web Vitals",
            "Links from other sites and brand mentions",
            "Whether any search engine or AI system actually indexes or cites the site",
            "Whether an inquiry form's endpoint exists, accepts these fields or delivers anything",
        ],
    }


def render(report):
    lines = [
        ("Gate: no blocker found in the files" if report["ready"] else "Gate: NOT READY TO LAUNCH"),
        f"SEO readiness {report['seo']['score']}/100 | GEO readiness {report['geo']['score']}/100",
        f"Rubric {report['rubric_version']} | {report['pages_scored']} page(s) scored | route manifest: {'yes' if report['route_manifest'] else 'no (every HTML file treated as indexable)'}",
    ]
    if report["blockers"]:
        lines.append(f"{report['blockers']} blocker(s): not ready to launch, whatever the scores say")
    if report["origin_note"]:
        lines.append(report["origin_note"])
    if report["note"]:
        lines.append(report["note"])
    elif report["seo"]["capped"]:
        lines.append(f"SEO capped at {BLOCKER_CAP}: a blocker on the homepage or at site level")
    lines += [
        "", "GEO breakdown:",
    ]
    lines += [f"  {r['points']:>2}/{r['max']}  {r['category']}: {r['basis']}" for r in report["geo"]["rows"]]
    if report["geo"]["capped"]:
        lines.append(f"  capped at {BLOCKER_CAP}: the homepage has no real content in its raw HTML")
    if report["inquiry_readiness"]:
        lines += ["", "Inquiry readiness (not part of either score; checks the markup only, not whether an inquiry arrives):"]
        lines += [f"  {'pass' if c['pass'] else 'FAIL'}  {c['check']} ({c['detail']})" for c in report["inquiry_readiness"]]
    lines += ["", f"Findings ({len(report['findings'])}):"]
    lines += [f"  [{f['severity']}] {f['where']} | {f['category']}: {f['message']}" for f in report["findings"]]
    lines += ["", "Not measured by this script:"] + [f"  - {item}" for item in report["not_measured"]]
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("dist", help="directory containing the built HTML")
    parser.add_argument("--origin", required=True, help="public origin the site will be served from, e.g. https://example.com")
    parser.add_argument("--routes", help="route manifest: a JSON list of paths or of {path, indexable, kind}")
    parser.add_argument("--profile", choices=("b2b-inquiry", "generic"), default="b2b-inquiry")
    parser.add_argument("--json", dest="json_out", help="write the full report to this file")
    parser.add_argument("--fail-under", type=int, default=None, help="exit 1 if either score is below this value")
    args = parser.parse_args(argv)
    if not Path(args.dist).is_dir():
        parser.error(f"not a directory: {args.dist}")
    if not re.fullmatch(r"https?://[^/\s]+", args.origin.rstrip("/")):
        parser.error("--origin must be a scheme and host, e.g. https://example.com")
    report = audit(args.dist, args.origin, load_routes(args.routes) if args.routes else None, args.profile)
    if args.json_out:
        Path(args.json_out).write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    # A console may not be able to encode a path or a quoted page title; show an escape instead of failing.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="backslashreplace")
    print(render(report))
    if args.fail_under is not None and min(report["seo"]["score"], report["geo"]["score"]) < args.fail_under:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
