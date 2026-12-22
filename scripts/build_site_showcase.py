#!/usr/bin/env python3
"""Keep the standalone-site style showcase in step with the skill's site assets.

The stylesheets and the effects script under skills/domain/b2b-inquiry-site/assets are the
source. The showcase page embeds a copy between marker comments so that it stays one
self-contained file. Run without arguments to rewrite the embedded copy, or with --check
to fail when it has drifted. Reads and writes only those files; no network.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "skills/domain/b2b-inquiry-site/assets"
SHOWCASE = ROOT / "knowledge/marketing/examples/standalone-site-style-showcase.html"
CSS = ("css/base.css", "css/styles.css", "css/layouts.css", "css/effects.css")
JS = ("js/effects.js",)
REGIONS = (("/* @assets:begin css", "/* @assets:end css */", CSS), ("// @assets:begin js", "// @assets:end js", JS))


def embed(page, assets=ASSETS):
    """Return the page with every marked region replaced by the current asset files."""
    for begin, end, names in REGIONS:
        if page.count(begin) != 1 or page.count(end) != 1:
            raise ValueError("showcase must contain exactly one region: " + begin)
        head, rest = page.split(begin, 1)
        marker_line, rest = rest.split("\n", 1)
        _, tail = rest.split(end, 1)
        body = "".join((assets / name).read_bytes().decode("utf-8") for name in names)
        page = head + begin + marker_line + "\n" + body + end + tail
    return page


def main(argv):
    current = SHOWCASE.read_bytes().decode("utf-8")
    built = embed(current)
    if "--check" in argv:
        if built != current:
            print("showcase is out of date: run python scripts/build_site_showcase.py")
            return 1
        print("showcase matches the site assets")
        return 0
    if built != current:
        SHOWCASE.write_bytes(built.encode("utf-8"))
        print("showcase rebuilt")
    else:
        print("showcase already up to date")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
