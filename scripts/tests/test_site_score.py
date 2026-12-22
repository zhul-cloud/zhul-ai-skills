"""Offline tests for the static-site SEO/GEO scorer."""
import ast
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "skills/domain/site-seo-geo-audit/scripts/site_score.py"
spec = importlib.util.spec_from_file_location("site_score", SCRIPT)
site_score = importlib.util.module_from_spec(spec)
spec.loader.exec_module(site_score)

ORIGIN = "https://example.test"
BODY = (
    "<p>Acme Flow Controls is a fictional maker of stainless ball valves for equipment builders, "
    "used here only to test static output.</p>"
    "<h2>Specifications</h2><table><tr><th>Pressure</th><td>1000 PSI</td></tr>"
    "<tr><th>Size</th><td>50 mm</td></tr><tr><th>Lead time</th><td>7 days</td></tr></table>"
    "<h2>How to order</h2><ul><li>Send size and quantity</li><li>Receive a written quote</li></ul>"
    + "<p>" + " ".join(["The valve body is machined from bar stock and pressure tested before packing."] * 12) + "</p>"
)


def page(route, title, graph, body=BODY, extra="", h1="Stainless ball valves"):
    url = ORIGIN + route
    description = f"{title}: a fictional specification page used to test static site output."
    return (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        f"<title>{title}</title><meta name=\"description\" content=\"{description}\">"
        f'<link rel="canonical" href="{url}">'
        f'<meta property="og:title" content="{title}"><meta property="og:description" content="{description}">'
        f'<meta property="og:image" content="{ORIGIN}/img.png">{extra}'
        f'<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": graph})}</script>'
        '</head><body><header><nav><a href="/">Home</a> <a href="/products/ax-100/">AX-100</a> '
        '<a href="/about/">About</a> <a href="/contact/">Contact</a></nav></header>'
        f"<main><h1>{h1}</h1>{body}</main></body></html>"
    )


CRUMB = {"@type": "BreadcrumbList", "itemListElement": []}
ORG = {"@type": "Organization", "name": "Acme Flow Controls", "url": ORIGIN + "/", "sameAs": ["https://example.test/profile"]}
ROUTES = [
    {"path": "/", "kind": "home"}, {"path": "/products/ax-100/", "kind": "product"},
    {"path": "/about/", "kind": "about"}, {"path": "/contact/", "kind": "contact"},
    {"path": "/thank-you/", "kind": "thank-you", "indexable": False},
]


def build_good(root):
    files = {
        "index.html": page("/", "Industrial Ball Valves for OEM Buyers", [ORG]),
        "products/ax-100/index.html": page(
            "/products/ax-100/", "AX-100 Stainless Ball Valve 1000 PSI",
            [CRUMB, {"@type": "Product", "name": "AX-100", "description": "Two-piece stainless ball valve"}]),
        "about/index.html": page("/about/", "About Acme Flow Controls Factory", [CRUMB, {"@type": "AboutPage"}]),
        "contact/index.html": page(
            "/contact/", "Contact Acme Flow Controls Sales", [CRUMB, {"@type": "ContactPage"}],
            body=BODY + '<form action="/api/inquiry" method="post"><input name="email"></form>'),
        "thank-you/index.html": page(
            "/thank-you/", "Thank You For Your Inquiry", [CRUMB], extra='<meta name="robots" content="noindex, follow">'),
        "404.html": "<!doctype html><title>Not found</title>",
        "robots.txt": "User-agent: *\nAllow: /\n\nUser-agent: GPTBot\nDisallow: /\n\nUser-agent: OAI-SearchBot\nAllow: /\n\n"
                      f"Sitemap: {ORIGIN}/sitemap.xml\n",
        "sitemap.xml": "<urlset>" + "".join(
            f"<url><loc>{ORIGIN}{r['path']}</loc></url>" for r in ROUTES if r.get("indexable", True)) + "</urlset>",
        "img.png": "",
    }
    for name, content in files.items():
        target = root / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
    routes = root.parent / "routes.json"
    routes.write_text(json.dumps(ROUTES), encoding="utf-8")
    return routes


class SiteScoreTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name) / "dist"
        self.routes = build_good(self.root)

    def run_audit(self, routes=True):
        manifest = site_score.load_routes(self.routes) if routes else None
        return site_score.audit(self.root, ORIGIN, manifest)

    def messages(self, report):
        return [(f["severity"], f["where"], f["message"]) for f in report["findings"]]

    def test_well_formed_site_scores_high_with_no_blockers(self):
        report = self.run_audit()
        self.assertEqual([m for m in self.messages(report) if m[0] != "minor"], [])
        self.assertGreaterEqual(report["seo"]["score"], 95)
        self.assertGreaterEqual(report["geo"]["score"], 95)
        self.assertEqual(report["pages_scored"], 4)
        self.assertTrue(all(c["pass"] for c in report["inquiry_readiness"]), report["inquiry_readiness"])

    def test_result_is_deterministic(self):
        self.assertEqual(self.run_audit(), self.run_audit())

    def test_graph_wrapper_is_not_reported_as_untyped_node(self):
        report = self.run_audit()
        self.assertFalse(any("JSON-LD" in m[2] for m in self.messages(report)))

    def test_script_rendered_homepage_is_a_blocker_and_caps_both_scores(self):
        (self.root / "index.html").write_text(
            page("/", "Industrial Ball Valves for OEM Buyers", [ORG],
                 body='<div id="root"></div><script>document.getElementById("root").innerHTML="x"</script>'),
            encoding="utf-8")
        report = self.run_audit()
        self.assertIn("blocker", [m[0] for m in self.messages(report) if m[1] == "/"])
        self.assertLessEqual(report["seo"]["pages"]["/"], 50)
        self.assertTrue(report["seo"]["capped"])
        self.assertLessEqual(report["seo"]["score"], 50)
        self.assertTrue(report["geo"]["capped"])
        self.assertLessEqual(report["geo"]["score"], 50)

    def test_noindex_on_an_indexable_page_is_found_without_a_sitemap(self):
        (self.root / "sitemap.xml").unlink()
        path = self.root / "products/ax-100/index.html"
        path.write_text(path.read_text(encoding="utf-8").replace(
            "<title>", '<meta name="robots" content="noindex"><title>'), encoding="utf-8")
        report = self.run_audit()
        self.assertIn(("blocker", "/products/ax-100/"), [m[:2] for m in self.messages(report)])
        self.assertLessEqual(report["seo"]["pages"]["/products/ax-100/"], 50)
        self.assertFalse(report["seo"]["capped"], "a blocker on an inner page lowers the average but does not cap the site")

    def test_manifest_mismatches_are_reported(self):
        (self.root / "orphan").mkdir()
        (self.root / "orphan/index.html").write_text(page("/orphan/", "An Undeclared Orphan Page", [CRUMB]), encoding="utf-8")
        (self.root / "about/index.html").unlink()
        report = self.run_audit()
        found = {m[1]: m[0] for m in self.messages(report) if m[1] in ("/orphan/", "/about/")}
        self.assertEqual(found, {"/orphan/": "major", "/about/": "blocker"})
        self.assertTrue(report["seo"]["capped"])

    def test_duplicate_titles_broken_links_and_missing_alt_are_majors(self):
        about = self.root / "about/index.html"
        about.write_text(page(
            "/about/", "Industrial Ball Valves for OEM Buyers", [CRUMB],
            body=BODY + '<a href="/missing/">gone</a><img src="/img.png" width="1" height="1">'), encoding="utf-8")
        text = " ".join(m[2] for m in self.messages(self.run_audit()) if m[0] == "major")
        for expected in ("share one title", "'/missing/'", "no alt text"):
            self.assertIn(expected, text)

    def test_product_without_price_is_not_penalised(self):
        report = self.run_audit()
        self.assertFalse(any("offers" in m[2].lower() or "price" in m[2].lower() for m in self.messages(report)))

    def test_missing_ai_policy_and_entity_lower_geo(self):
        (self.root / "robots.txt").write_text("User-agent: *\nAllow: /\n", encoding="utf-8")
        (self.root / "index.html").write_text(
            page("/", "Industrial Ball Valves for OEM Buyers", [{"@type": "WebPage"}]), encoding="utf-8")
        rows = {r["category"]: r["points"] for r in self.run_audit()["geo"]["rows"]}
        self.assertEqual(rows["AI crawler policy"], 0)
        self.assertEqual(rows["Entity clarity"], 8)

    def test_without_manifest_every_file_is_treated_as_indexable(self):
        report = self.run_audit(routes=False)
        self.assertFalse(report["route_manifest"])
        self.assertIn(("blocker", "/thank-you/"), [m[:2] for m in self.messages(report)])

    def test_cli_writes_json_and_applies_fail_under(self):
        out = Path(self._tmp.name) / "report.json"
        args = [str(self.root), "--origin", ORIGIN, "--routes", str(self.routes), "--json", str(out)]
        import contextlib
        import io
        with contextlib.redirect_stdout(io.StringIO()) as stdout:
            self.assertEqual(site_score.main(args + ["--fail-under", "90"]), 0)
            self.assertEqual(site_score.main(args + ["--fail-under", "101"]), 1)
        self.assertIn("Not measured by this script", stdout.getvalue())
        self.assertEqual(json.loads(out.read_text(encoding="utf-8"))["tool"], "zhul-site-score")

    def test_script_imports_no_network_or_process_module(self):
        tree = ast.parse(SCRIPT.read_text(encoding="utf-8"))
        imported = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imported.update(a.name for a in node.names)
            elif isinstance(node, ast.ImportFrom):
                imported.add(node.module)
        self.assertEqual(imported, {"argparse", "json", "re", "sys", "html.parser", "pathlib", "urllib.parse"})


if __name__ == "__main__":
    unittest.main()
