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
    "<p>The body and end cap are machined from stainless bar stock on the same lathe so the threads stay "
    "concentric. Each seat is pressed in by hand and checked with a gauge. After assembly the valve is filled with "
    "water and held at one and a half times its working pressure while an inspector looks for weeping at the stem "
    "and the body joint. A valve that passes is drained, dried with air and bagged on its own. The lot number is "
    "laser marked on the handle, which lets a buyer trace a shipment back to the bar it was cut from. Spare seats "
    "and stem seals for every size are kept on the shelf, and a repair kit ships the next working day. Buyers who "
    "need a different handle colour or a locking plate can ask for it when they send their quantity.</p>"
)
FILLER = "<p>" + " ".join(["The valve body is machined from bar stock and pressure tested before packing."] * 12) + "</p>"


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


CRUMB = {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": ORIGIN + "/"}]}
ORG = {"@type": "Organization", "name": "Acme Flow Controls", "url": ORIGIN + "/", "sameAs": ["https://directory.example/acme-flow"]}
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
        "404.html": '<!doctype html><title>Not found</title><a href="/">Home</a>',
        "robots.txt": "User-agent: *\nAllow: /\n\nUser-agent: GPTBot\nDisallow: /\n\nUser-agent: OAI-SearchBot\nAllow: /\n\n"
                      f"Sitemap: {ORIGIN}/sitemap.xml\n",
        "sitemap.xml": '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(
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

    def test_without_manifest_a_page_own_noindex_is_respected(self):
        report = self.run_audit(routes=False)
        self.assertFalse(report["route_manifest"])
        self.assertEqual(report["pages_scored"], 4)
        self.assertEqual([m for m in self.messages(report) if m[0] != "minor"], [])

    def test_repeated_sentence_is_not_counted_as_content(self):
        (self.root / "about/index.html").write_text(
            page("/about/", "About Acme Flow Controls Factory", [CRUMB, {"@type": "AboutPage"}],
                 body="<p>Acme Flow Controls is a fictional maker of valves.</p>" + FILLER), encoding="utf-8")
        report = self.run_audit()
        about = [m for m in self.messages(report) if m[1] == "/about/"]
        self.assertTrue(any(m[0] == "major" and "repeated 12 times" in m[2] for m in about), about)
        self.assertTrue(any("words" in m[2] for m in about), about)
        self.assertLess({r["category"]: r["points"] for r in report["geo"]["rows"]}["Content present in raw HTML"], 25)

    def test_hollow_signals_do_not_earn_points(self):
        (self.root / "index.html").write_text(page(
            "/", "Industrial Ball Valves for OEM Buyers",
            [{"@type": "Organization", "name": "Acme", "url": ORIGIN + "/", "sameAs": [ORIGIN + "/profile"]}]), encoding="utf-8")
        (self.root / "about/index.html").write_text(page(
            "/about/", "About Acme Flow Controls Factory", [{"@type": "BreadcrumbList", "itemListElement": []}]), encoding="utf-8")
        (self.root / "404.html").write_text("<!doctype html><title>Not found</title>", encoding="utf-8")
        (self.root / "sitemap.xml").write_text((self.root / "sitemap.xml").read_text(encoding="utf-8").replace(
            ' xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"', ""), encoding="utf-8")
        report = self.run_audit()
        text = " ".join(m[2] for m in self.messages(report))
        for expected in ("BreadcrumbList has no items", "no link back", "sitemap namespace"):
            self.assertIn(expected, text)
        self.assertEqual({r["category"]: r["points"] for r in report["geo"]["rows"]}["Entity clarity"], 16)

    def test_blocking_ai_search_crawlers_is_reported_but_still_a_stated_policy(self):
        (self.root / "robots.txt").write_text(
            "User-agent: OAI-SearchBot\nUser-agent: GPTBot\nDisallow: /\n\nUser-agent: *\nAllow: /\n"
            f"Sitemap: {ORIGIN}/sitemap.xml\n", encoding="utf-8")
        report = self.run_audit()
        self.assertTrue(any("blocks AI search crawler(s) oai-searchbot" in m[2] for m in self.messages(report)))
        self.assertEqual({r["category"]: r["points"] for r in report["geo"]["rows"]}["AI crawler policy"], 15)

    def test_placeholders_are_reported_and_not_counted_as_content(self):
        (self.root / "about/index.html").write_text(
            page("/about/", "About Acme Flow Controls Factory", [CRUMB, {"@type": "AboutPage"}],
                 body=BODY + "<p>[[TODO: company address and year founded]]</p><p>[TODO-ACME: phone]</p>"), encoding="utf-8")
        report = self.run_audit()
        self.assertTrue(any(m[0] == "major" and "2 visible TODO placeholder(s)" in m[2] for m in self.messages(report)))

    def test_inner_page_blocker_and_test_domain_are_called_out(self):
        path = self.root / "products/ax-100/index.html"
        path.write_text(path.read_text(encoding="utf-8").replace(
            "<title>", '<meta name="robots" content="noindex"><title>'), encoding="utf-8")
        report = self.run_audit()
        self.assertEqual(report["blockers"], 1)
        text = site_score.render(report)
        self.assertIn("1 blocker(s): not ready to launch", text)
        self.assertIn("reserved test domain", text)

    def test_no_scored_page_is_stated_instead_of_implying_a_bad_page(self):
        routes = [{"path": r["path"], "kind": r.get("kind", ""), "indexable": False} for r in ROUTES]
        self.routes.write_text(json.dumps(routes), encoding="utf-8")
        report = self.run_audit()
        self.assertEqual(report["pages_scored"], 0)
        self.assertIn("No indexable page was scored", site_score.render(report))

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
