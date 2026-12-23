"""Structural check of one B2B inquiry site delivery. Standard library only, read-only, offline.

Checks what the delivery is made of and that its parts agree with each other. It does not
check page markup (the site scorer does that), facts, rendering or whether inquiries arrive.
"""
import json
import re
import sys
from pathlib import Path

CONTRACT_ID = "b2b-inquiry-site-delivery"
VERSION = "0.4.1"
KINDS = ("home", "listing", "product", "about", "contact", "thank-you", "article", "legal", "other")
PATH = re.compile(r"^/([a-z0-9][a-z0-9-]*/)*$")
LANG = re.compile(r"^[A-Za-z]{2,3}(-[A-Za-z0-9]{2,8})*$")
SECTIONS = ("事实表", "路由清单", "文件清单", "评分与问题清单", "询盘就绪检查", "占位与待补清单", "未验证事项", "上线前待办")
SITE_FILES = ("404.html", "robots.txt", "sitemap.xml")


def check_routes(routes):
    """Return a list of problems with a route manifest; empty means it meets the contract."""
    if not isinstance(routes, list) or not routes:
        return ["routes.json must be a non-empty array"]
    problems, seen = [], set()
    for index, item in enumerate(routes):
        where = f"routes[{index}]"
        if not isinstance(item, dict):
            problems.append(f"{where} must be an object")
            continue
        path, kind = item.get("path"), item.get("kind")
        if not isinstance(path, str) or not PATH.fullmatch(path):
            problems.append(f"{where}.path must be a lowercase path that starts and ends with '/'")
        elif path in seen:
            problems.append(f"{where}.path repeats {path}")
        else:
            seen.add(path)
        if kind not in KINDS:
            problems.append(f"{where}.kind must be one of {', '.join(KINDS)}")
        if "indexable" in item and not isinstance(item["indexable"], bool):
            problems.append(f"{where}.indexable must be true or false")
        if kind == "thank-you" and item.get("indexable") is not False:
            problems.append(f"{where} is a thank-you page and must set indexable to false")
        if kind == "home" and path != "/":
            problems.append(f"{where} is the home page and must use the path '/'")
        if "lang" in item and not (isinstance(item["lang"], str) and LANG.fullmatch(item["lang"])):
            problems.append(f"{where}.lang must be a language tag")
    homes = sum(1 for item in routes if isinstance(item, dict) and item.get("kind") == "home")
    if homes != 1:
        problems.append(f"exactly one home page is required, found {homes}")
    return problems


def check_notes(text):
    """Return problems with the section headings of delivery-notes.md."""
    headings = [line[3:].strip() for line in text.splitlines() if line.startswith("## ")]
    found = [next((i for i, h in enumerate(headings) if h.startswith(name)), None) for name in SECTIONS]
    problems = [f"delivery-notes.md has no section '{name}'" for name, i in zip(SECTIONS, found) if i is None]
    present = [i for i in found if i is not None]
    if not problems and present != sorted(present):
        problems.append("delivery-notes.md sections are out of order")
    return problems


def check_delivery(root):
    """Return problems with a delivery directory that holds dist/, routes.json and delivery-notes.md."""
    root = Path(root)
    dist, manifest, notes = root / "dist", root / "routes.json", root / "delivery-notes.md"
    problems = [f"{p.name} is missing" for p in (dist, manifest, notes) if not p.exists()]
    if (dist / "delivery-notes.md").exists() or (dist / "routes.json").exists():
        problems.append("delivery-notes.md and routes.json must sit beside dist, not inside it")
    if notes.exists():
        problems += check_notes(notes.read_text(encoding="utf-8"))
    routes = None
    if manifest.exists():
        try:
            routes = json.loads(manifest.read_text(encoding="utf-8"))
        except ValueError as exc:
            problems.append(f"routes.json is not valid JSON: {exc}")
        else:
            problems += check_routes(routes)
    if not dist.is_dir():
        return problems
    problems += [f"dist/{name} is missing" for name in SITE_FILES if not (dist / name).is_file()]
    if isinstance(routes, list):
        declared = {item["path"] for item in routes if isinstance(item, dict) and isinstance(item.get("path"), str)}
        for path in sorted(declared):
            if PATH.fullmatch(path) and not (dist / path.strip("/") / "index.html").is_file():
                problems.append(f"route {path} has no file dist{path}index.html")
        for page in sorted(dist.rglob("index.html")):
            route = "/" + page.parent.relative_to(dist).as_posix().strip(".") + "/"
            route = "/" if route == "//" else route
            if route not in declared:
                problems.append(f"dist{route}index.html is not in routes.json")
    return problems


def main(argv):
    if len(argv) != 2:
        print("usage: validate.py DELIVERY_DIR", file=sys.stderr)
        return 2
    problems = check_delivery(argv[1])
    for problem in problems:
        print("-", problem)
    print(f"{CONTRACT_ID} {VERSION}: {'structure ok' if not problems else str(len(problems)) + ' problem(s)'}"
          " (structure only; page rules, facts and rendering are checked elsewhere)")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
