"""Offline adaptation of agent-wechat-reader v1.0.1; no network or CLI.
Source: https://github.com/Githun1314/agent-wechat-reader/blob/0d5b167239f135934dced0411b0fb887d35bf9be/skills/wechat-article-reader/scripts/read_wechat_article.py
Original Git blob: 883e63e36cdc9ccfc64042cbec9b96f8d0d1476b
Copyright (c) 2026 Luos. MIT; see wechat-reader-LICENSE.txt.
ZHUL modifications: only extraction/metadata; strict container, visible text, no
image/link destinations or network, reject verification and ambiguous roots.
Metadata is unverified and not promoted to the ZHUL v0.1.0 source record.
"""
from __future__ import annotations
import datetime as dt
import html.parser
import re
from typing import Any

class ReaderError(ValueError):
    pass

VOID_TAGS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input", "link",
    "meta", "param", "source", "track", "wbr",
}
DROP_TAGS = {
    "script", "style", "noscript", "iframe", "object", "svg", "canvas",
    "form", "button", "select", "textarea", "template", "video", "audio", "mpvoice", "mpvideo",
}
VERIFY_MARKERS = (
    "环境异常", "请完成验证", "安全验证", "去验证", "访问过于频繁",
    "verify_wx", "waf_captcha",
)


ACCESS_MARKERS = ("环境异常", "请完成验证", "访问过于频繁", "该内容已被发布者删除",
                  "此内容因违规无法查看", "security verification", "captcha")

def looks_like_verification(html: str) -> bool:
    head = html[:20000].lower()
    marker_hits = sum(marker.lower() in head for marker in VERIFY_MARKERS)
    has_content_root = bool(re.search(r'id=["\']js_content["\']', html, re.I))
    title_is_verify = bool(re.search(
        r"<title>[^<]*(?:验证|verification|环境异常)[^<]*</title>", head, re.I
    ))
    return title_is_verify or (marker_hits >= 2 and not has_content_root)


class TextWriter:
    """Adapted MarkdownWriter: plain text, never emit resource destinations."""
    blocks = frozenset("p div section article h1 h2 h3 h4 h5 h6 li blockquote pre tr br hr".split())

    def __init__(self) -> None:
        self.parts: list[str] = []

    def start(self, tag, attrs):
        if tag in self.blocks:
            self.parts.append("\n")

    def end(self, tag):
        if tag in self.blocks:
            self.parts.append("\n")

    def data(self, value: str) -> None:
        self.parts.append(value)

    def output(self) -> str:
        text = "".join(self.parts).replace("\u200b", "").replace("\ufeff", "")
        return "\n".join(line for line in (" ".join(v.split()) for v in text.splitlines()) if line)


class ArticleParser(html.parser.HTMLParser):
    """Adapted upstream container/metadata parser; strict visible text and fail closed."""
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.writer = TextWriter()
        self.in_content = False
        self.content_depth = 0
        self.found_content = False
        self.meta: dict[str, str] = {}
        self.capture_id: str | None = None
        self.capture_parts: list[str] = []
        self.stack = []
        self.outside_stack = []
        self.outside = []
        self.root_count = 0
        self.bad = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = {k.lower(): v for k, v in attrs}
        hidden = (tag in DROP_TAGS or "hidden" in data or
                  (data.get("aria-hidden") or "").lower() == "true" or
                  bool(re.search(r"(?:^|;)\s*(?:display\s*:\s*none|visibility\s*:\s*hidden)\s*(?:!important)?\s*(?:;|$)",
                                 data.get("style") or "", re.I)))
        element_id = data.get("id") or ""
        if self.in_content:
            if element_id == "js_content":
                self.bad = True
            suppressed = self.stack[-1][1] or hidden
            if not suppressed:
                self.writer.start(tag, attrs)
            if tag not in VOID_TAGS:
                self.stack.append((tag, suppressed))
            return

        suppressed = hidden or bool(self.outside_stack and self.outside_stack[-1][1])
        if element_id == "js_content":
            # Count hidden/invalid roots too: never accept a decoy or hidden container.
            self.root_count += 1
            if suppressed or tag not in {"div", "section", "article"}:
                self.bad = True
            else:
                self.in_content = True
                self.found_content = True
                self.stack.append((tag, False))
                return
        if not suppressed:
            if tag == "meta":
                key = (data.get("property") or data.get("name") or "").lower()
                value = (data.get("content") or "").strip()
                if key and value:
                    self.meta.setdefault(key, value)
            if element_id in {"activity-name", "js_name", "profileBt", "publish_time"}:
                self.capture_id = element_id
                self.capture_parts = []
        if tag not in VOID_TAGS:
            self.outside_stack.append((tag, suppressed))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID_TAGS:
            self.handle_endtag(tag)

    def handle_endtag(self, tag: str) -> None:
        if tag in VOID_TAGS:
            return
        if self.in_content:
            if not self.stack or self.stack[-1][0] != tag:
                self.bad = True
                return
            _, suppressed = self.stack.pop()
            if not suppressed:
                self.writer.end(tag)
            if not self.stack:
                self.in_content = False
            return
        # Outside markup need not be XML. Do not clear a suppressed ancestor on
        # a mismatch; conservative rejection/omission rather than accepting a decoy.
        if self.outside_stack and self.outside_stack[-1][0] == tag:
            self.outside_stack.pop()
        elif self.outside_stack and self.outside_stack[-1][1]:
            self.bad = True
        if self.capture_id:
            value = " ".join("".join(self.capture_parts).split())
            if value:
                self.meta.setdefault(f"id:{self.capture_id}", value)
            self.capture_id = None
            self.capture_parts = []

    def handle_data(self, data: str) -> None:
        if self.in_content:
            if not self.stack[-1][1]:
                self.writer.data(data)
        elif not self.outside_stack or not self.outside_stack[-1][1]:
            self.outside.append(data)
            if self.capture_id:
                self.capture_parts.append(data)


def first_match(patterns: list[str], source: str) -> str:
    for pattern in patterns:
        match = re.search(pattern, source, re.I | re.S)
        if match:
            value = match.group(1).strip()
            if value:
                return value
    return ""


def parse_article(html_text: str) -> dict[str, Any]:
    parser = ArticleParser()
    parser.feed(html_text)
    parser.close()
    body = parser.writer.output()
    outside = " ".join(parser.outside).casefold()
    if looks_like_verification(html_text) or any(marker in outside for marker in ACCESS_MARKERS):
        raise ReaderError("platform verification/deletion page")
    if parser.root_count != 1 or parser.in_content or parser.bad or not parser.found_content:
        raise ReaderError("missing, duplicate or malformed article container")
    if not body:
        raise ReaderError("article container contains no text")

    title = (
        parser.meta.get("og:title")
        or parser.meta.get("twitter:title")
        or parser.meta.get("id:activity-name")
        or first_match([
            r"var\s+msg_title\s*=\s*['\"](.*?)['\"]\s*;",
            r"window\.msg_title\s*=\s*['\"](.*?)['\"]\s*;",
        ], html_text)
        or ""
    )
    author = (
        parser.meta.get("author")
        or parser.meta.get("article:author")
        or parser.meta.get("id:js_name")
        or parser.meta.get("id:profileBt")
        or first_match([
            r"var\s+nickname\s*=\s*['\"](.*?)['\"]\s*;",
            r"author\s*:\s*['\"](.*?)['\"]",
        ], html_text)
    )
    publish_time = (
        parser.meta.get("article:published_time")
        or parser.meta.get("id:publish_time")
    )
    if not publish_time:
        timestamp = first_match([r"var\s+ct\s*=\s*['\"](\d+)['\"]"], html_text)
        if timestamp:
            try:
                publish_time = dt.datetime.fromtimestamp(int(timestamp)).astimezone().isoformat(timespec="minutes")
            except (ValueError, OSError, OverflowError):
                publish_time = timestamp

    return {
        "title": " ".join(title.split()),
        "author": " ".join(author.split()),
        "publish_time": publish_time,
        "body": body,
        "found_content": parser.found_content,
        "image_count": None,
    }

