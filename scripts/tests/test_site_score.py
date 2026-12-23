"""Offline tests for the static-site SEO/GEO scorer."""
import ast
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "skills/domain/site-seo-geo-audit/scripts/site_score.py"
spec = importlib.util.spec_from_file_location("site_score", SCRIPT)
site_score = importlib.util.module_from_spec(spec)
spec.loader.exec_module(site_score)

ORIGIN = "https://example.test"
# The company and product are fictional. Each page has content of its own, so the
# baseline site is clean under the near-duplicate check.
BODY = (
    "<p>The AX-100 is a two-piece stainless ball valve for water, air and light oil lines on packaged equipment, "
    "sold in threaded sizes from a quarter inch upward.</p>"
    "<h2>Specifications</h2><table><tr><th>Pressure</th><td>1000 PSI</td></tr>"
    "<tr><th>Size</th><td>50 mm</td></tr><tr><th>Lead time</th><td>7 days</td></tr></table>"
    "<h2>How to order</h2><ul><li>Send size and quantity</li><li>Receive a written quote</li></ul>"
    "<p>The body and end cap are machined from stainless bar stock on the same lathe so the threads stay "
    "concentric. Each seat is pressed in by hand and checked with a gauge. After assembly the valve is filled with "
    "water and held at one and a half times its working pressure while an inspector looks for weeping at the stem "
    "and the body joint. A valve that passes is drained, dried with air and bagged on its own. The lot number is "
    "laser marked on the handle, which lets a buyer trace a shipment back to the bar it was cut from. Spare seats "
    "and stem seals for every size are kept on the shelf, and a repair kit ships the next working day. Buyers who "
    'need a different handle colour or a locking plate can ask for it when they send their quantity.</p>'
    '<p><a href="/contact/">Ask for a quote on the AX-100</a></p>'
)
HOME_BODY = (
    "<p>Acme Flow Controls builds stainless ball valves for companies that assemble skids, pumps and filtration "
    "units and need the same part to arrive the same way every month.</p>"
    "<h2>What we supply</h2><ul><li>Two-piece threaded valves up to 50 mm</li><li>Seat and seal kits for every size</li>"
    "<li>Handles in 4 colours with an optional locking plate</li></ul>"
    "<h2>How buyers work with us</h2><table><tr><th>Smallest order</th><td>50 pcs</td></tr>"
    "<tr><th>Stock sizes ship in</th><td>7 days</td></tr><tr><th>Working pressure</th><td>1000 PSI</td></tr></table>"
    "<p>Most of our customers are purchasing teams at equipment builders. They send a drawing or a part number, "
    "we confirm the thread standard and the seat material, and the first cartons leave once a sample has been "
    "approved. Repeat orders reuse that approved sample as the reference, which keeps one batch looking like the "
    "next. Engineers who are still choosing a valve can start from the product page, where the dimensions and the "
    "pressure rating are listed in full, and purchasing staff who already know what they need can go straight to "
    "the inquiry form. Either way a person reads the message and answers with a price, a carton count and a ship "
    "date rather than an automatic reply.</p>"
)
ABOUT_BODY = (
    "<p>Acme Flow Controls is a small machining and assembly shop that has made one family of threaded stainless "
    "valves since it opened, and sells them to equipment builders rather than to distributors.</p>"
    "<h2>The workshop</h2><ul><li>6 lathes turning bar from 12 mm to 80 mm</li><li>2 assembly benches</li>"
    "<li>1 hydrostatic test stand rated to 3000 PSI</li></ul>"
    "<h2>How quality is kept</h2><p>Every operator signs the traveller that follows a lot through the shop, so a "
    "complaint about a thread or a leaking stem can be traced to a machine and a shift. Gauges are checked against "
    "a master set at the start of each week and the record hangs beside the bench. Nothing leaves without a "
    "pressure test, and the test sheet for a lot is kept for 5 years. Visitors are welcome to walk the floor; most "
    "buyers who do so spend their time at the test stand and at the packing table, because those two places show "
    "how a shipment will actually arrive. The owners still answer the technical questions themselves, which is why "
    "replies sometimes take a day when the shop is busy.</p>"
)
CONTACT_BODY = (
    "<p>Send the valve size, thread standard and quantity you need and a member of the sales desk will reply with "
    "a written price, a carton count and the earliest ship date.</p>"
    "<h2>What to include</h2><ul><li>Size in inches or mm</li><li>NPT or BSPT thread</li><li>Quantity per size, "
    "50 pcs or more</li><li>Destination port or postcode</li></ul>"
    "<h2>After you send it</h2><p>The message goes to the sales desk mailbox and is read by a person. If a drawing "
    "is attached it is passed to the workshop before any price is given, so that the quote matches the part and not "
    "a guess at it. Samples can be arranged for orders above 200 pcs and normally leave within 7 days. Buyers who "
    "prefer a call can leave a number and a time, and should say which time zone they are in. Questions about an "
    "order already placed are answered faster when the purchase order number is in the subject line. We do not add "
    "addresses from this form to any mailing list; the details are used to answer the inquiry and to prepare the "
    "shipping documents if an order follows.</p>"
    '<form action="/api/inquiry" method="post"><label>Email <input type="email" name="email" required></label>'
    '<button type="submit">Send inquiry</button></form>'
)
# A complete one-pixel PNG, so the baseline site references a real image.
PNG = bytes.fromhex(
    "89504e470d0a1a0a0000000d4948445200000001000000010806000000"
    "1f15c4890000000d49444154789c6360000002000001e221bc330000000049454e44ae426082")
FILLER = "<p>" + " ".join(["The valve body is machined from bar stock and pressure tested before packing."] * 12) + "</p>"


def page(route, title, graph, body=BODY, extra="", h1="Stainless ball valves"):
    url = ORIGIN + route
    description = f"{title}. Sizes, materials, order quantities and lead times for buyers at equipment builders."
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
ORG = {"@type": "Organization", "name": "Acme Flow Controls", "url": ORIGIN + "/", "sameAs": ["https://profiles.industry-directory.net/acme-flow-controls"]}
ROUTES = [
    {"path": "/", "kind": "home"}, {"path": "/products/ax-100/", "kind": "product"},
    {"path": "/about/", "kind": "about"}, {"path": "/contact/", "kind": "contact"},
    {"path": "/thank-you/", "kind": "thank-you", "indexable": False},
]


def build_good(root):
    files = {
        "index.html": page("/", "Industrial Ball Valves for OEM Buyers", [ORG], body=HOME_BODY, h1="Stainless ball valves for equipment builders"),
        "products/ax-100/index.html": page(
            "/products/ax-100/", "AX-100 Stainless Ball Valve 1000 PSI",
            [CRUMB, {"@type": "Product", "name": "AX-100", "description": "Two-piece stainless ball valve"}], h1="AX-100 two-piece ball valve"),
        "about/index.html": page("/about/", "About Acme Flow Controls Factory", [CRUMB, {"@type": "AboutPage"}], body=ABOUT_BODY, h1="About the workshop"),
        "contact/index.html": page(
            "/contact/", "Contact Acme Flow Controls Sales", [CRUMB, {"@type": "ContactPage"}], body=CONTACT_BODY, h1="Request a quote"),
        "thank-you/index.html": page(
            "/thank-you/", "Thank You For Your Inquiry", [CRUMB], extra='<meta name="robots" content="noindex, follow">',
            body="<p>Your inquiry has reached the sales desk.</p>", h1="Thank you"),
        "404.html": '<!doctype html><title>Not found</title><a href="/">Home</a>',
        "robots.txt": "User-agent: *\nAllow: /\n\nUser-agent: GPTBot\nDisallow: /\n\nUser-agent: OAI-SearchBot\nAllow: /\n\n"
                      f"Sitemap: {ORIGIN}/sitemap.xml\n",
        "sitemap.xml": '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(
            f"<url><loc>{ORIGIN}{r['path']}</loc></url>" for r in ROUTES if r.get("indexable", True)) + "</urlset>",
        "img.png": PNG,
    }
    for name, content in files.items():
        target = root / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content if isinstance(content, bytes) else content.encode("utf-8"))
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
        (self.root / "index.html").write_text(page(
            "/", "Industrial Ball Valves for OEM Buyers",
            [{"@type": "Organization", "name": "Acme", "url": ORIGIN + "/", "sameAs": ["https://directory.example/acme"]}],
            body=HOME_BODY), encoding="utf-8")
        rows = {r["category"]: r["points"] for r in self.run_audit()["geo"]["rows"]}
        self.assertEqual(rows["Entity clarity"], 16, "a profile on a reserved test domain is not evidence either")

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
                 body=ABOUT_BODY + "<p>[[TODO: company address and year founded]]</p><p>[TODO-ACME: phone]</p>"), encoding="utf-8")
        report = self.run_audit()
        self.assertTrue(any(m[0] == "blocker" and "2 visible TODO placeholder(s)" in m[2] for m in self.messages(report)))
        self.assertEqual(report["seo"]["pages"]["/about/"], 50)
        self.assertEqual(report["blockers"], 1)
        self.assertIn("not ready to launch", site_score.render(report))

    def test_inner_page_blocker_and_test_domain_are_called_out(self):
        path = self.root / "products/ax-100/index.html"
        path.write_text(path.read_text(encoding="utf-8").replace(
            "<title>", '<meta name="robots" content="noindex"><title>'), encoding="utf-8")
        report = self.run_audit()
        self.assertEqual(report["blockers"], 1)
        text = site_score.render(report)
        self.assertIn("1 blocker(s): not ready to launch", text)
        self.assertTrue(text.startswith("Gate: NOT READY TO LAUNCH"))
        self.assertFalse(report["ready"])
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

    def test_pages_sharing_one_body_are_reported_and_earn_no_per_page_geo_credit(self):
        (self.root / "about/index.html").write_text(
            page("/about/", "About Acme Flow Controls Factory", [CRUMB, {"@type": "AboutPage"}]), encoding="utf-8")
        report = self.run_audit()
        twins = {m[1] for m in self.messages(report) if m[0] == "blocker" and "also appears on" in m[2]}
        self.assertEqual(twins, {"/about/", "/products/ax-100/"}, "an identical page has no content of its own")
        self.assertEqual({report["seo"]["pages"][r] for r in twins}, {50})
        self.assertFalse(report["seo"]["capped"], "neither copy is the homepage")
        rows = {r["category"]: r["points"] for r in report["geo"]["rows"]}
        self.assertEqual(rows["Content present in raw HTML"], 13, "25 x 2/4 = 12.5, rounded half up; only the two pages with content of their own count")
        self.assertLessEqual(report["seo"]["score"], 75)

    def test_page_that_mostly_repeats_another_but_adds_a_section_is_a_major_not_a_blocker(self):
        own = ("<p>Visitors are welcome to walk the floor, and most of them spend their time at the test stand and the "
               "packing table because those two places show how a shipment will arrive.</p>")
        (self.root / "about/index.html").write_text(
            page("/about/", "About Acme Flow Controls Factory", [CRUMB, {"@type": "AboutPage"}], body=BODY + own), encoding="utf-8")
        found = [m for m in self.messages(self.run_audit()) if m[1] == "/about/" and "also appears on" in m[2]]
        self.assertEqual([m[0] for m in found], ["major"], found)

    def test_page_that_reuses_a_paragraph_but_adds_its_own_content_is_not_a_twin(self):
        (self.root / "about/index.html").write_text(
            page("/about/", "About Acme Flow Controls Factory", [CRUMB, {"@type": "AboutPage"}],
                 body=ABOUT_BODY + "<p>Each seat is pressed in by hand and checked with a gauge.</p>"), encoding="utf-8")
        self.assertFalse(any("also appears on" in m[2] for m in self.messages(self.run_audit())))

    def test_image_references_to_missing_or_empty_files_cost_more_than_leaving_them_out(self):
        declared = self.run_audit()["seo"]["score"]
        (self.root / "img.png").write_text("", encoding="utf-8")
        about = self.root / "about/index.html"
        about.write_text(about.read_text(encoding="utf-8").replace(
            "<h2>The workshop</h2>", '<img src="/gone.png" alt="Test stand" width="4" height="3"><h2>The workshop</h2>'), encoding="utf-8")
        broken = self.run_audit()
        text = " ".join(m[2] for m in self.messages(broken) if m[0] == "major")
        self.assertIn("og:image", text)
        self.assertIn("/gone.png", text)
        (self.root / "img.png").write_text("placeholder bytes standing in for a real image", encoding="utf-8")
        self.assertTrue(any("og:image" in m[2] and "not an image" in m[2] for m in self.messages(self.run_audit())),
                        "a text file named .png is not a share image")
        for path in self.root.rglob("*.html"):
            path.write_text(path.read_text(encoding="utf-8").replace(f'<meta property="og:image" content="{ORIGIN}/img.png">', ""), encoding="utf-8")
        removed = self.run_audit()
        self.assertFalse(any("og:image" in m[2] and m[0] == "major" for m in self.messages(removed)))
        self.assertGreater(removed["seo"]["score"], broken["seo"]["score"])
        self.assertLess(removed["seo"]["score"], declared)

    def test_inquiry_checks_need_a_submit_control_and_a_route_in_the_product_content(self):
        checks = lambda r: {c["check"]: c["pass"] for c in r["inquiry_readiness"]}
        self.assertTrue(all(checks(self.run_audit()).values()))
        contact = self.root / "contact/index.html"
        contact.write_text(contact.read_text(encoding="utf-8").replace('<button type="submit">Send inquiry</button>', ""), encoding="utf-8")
        product = self.root / "products/ax-100/index.html"
        product.write_text(product.read_text(encoding="utf-8").replace('<p><a href="/contact/">Ask for a quote on the AX-100</a></p>', ""), encoding="utf-8")
        result = checks(self.run_audit())
        self.assertFalse(result["Inquiry forms can be submitted"])
        self.assertFalse(result["Every product page offers an inquiry route in its own content"],
                         "the Contact link in the shared navigation is not a route for this product")
        self.assertTrue(result["Inquiry forms declare where they submit"])
        contact.write_text(page("/contact/", "Contact Acme Flow Controls Sales", [CRUMB, {"@type": "ContactPage"}],
                                body=CONTACT_BODY.split("<form")[0] + '<p><a href="mailto:sales@example.test">Email the sales desk</a></p>'), encoding="utf-8")
        self.assertFalse(any("form" in name.lower() for name in checks(self.run_audit())), "no form, so the form checks are left out")

    def test_contact_page_is_recognised_by_its_slug_or_markup_without_a_manifest(self):
        rows = lambda r: {x["category"]: x["points"] for x in r["geo"]["rows"]}
        (self.root / "contact").rename(self.root / "request-a-quote")
        path = self.root / "request-a-quote/index.html"
        html = path.read_text(encoding="utf-8").replace(f"{ORIGIN}/contact/", f"{ORIGIN}/request-a-quote/")
        path.write_text(html, encoding="utf-8")
        self.assertEqual(rows(self.run_audit(routes=False))["Entity clarity"], 20)
        (self.root / "request-a-quote").rename(self.root / "talk-to-us")
        path = self.root / "talk-to-us/index.html"
        path.write_text(html.replace("/request-a-quote/", "/talk-to-us/"), encoding="utf-8")
        self.assertEqual(rows(self.run_audit(routes=False))["Entity clarity"], 20, "ContactPage markup is enough")
        path.write_text(path.read_text(encoding="utf-8").replace('"ContactPage"', '"WebPage"'), encoding="utf-8")
        self.assertEqual(rows(self.run_audit(routes=False))["Entity clarity"], 16)

    def test_tables_and_lists_without_full_stops_count_as_content(self):
        rows = "".join(f"<tr><th>Size {i} mm with NPT thread</th><td>Rated {900 + i} PSI at {100 + i} degrees with a PTFE seat</td></tr>" for i in range(1, 17))
        body = ("<p>The AX-200 range covers sixteen threaded sizes for water and air lines on packaged equipment</p>"
                f"<h2>Ratings</h2><table>{rows}</table><h2>Ordering</h2><ul><li>Send the size and the quantity</li></ul>"
                '<p><a href="/contact/">Ask for a quote on the AX-200</a></p>')
        (self.root / "products/ax-100/index.html").write_text(page(
            "/products/ax-100/", "AX-100 Stainless Ball Valve 1000 PSI",
            [CRUMB, {"@type": "Product", "name": "AX-100", "description": "Two-piece stainless ball valve"}], body=body, h1="AX-200 ratings"), encoding="utf-8")
        report = self.run_audit()
        self.assertFalse([m for m in self.messages(report) if m[1] == "/products/ax-100/" and "words" in m[2]],
                         "a specification table is content even though no cell ends in a full stop")
        self.assertEqual(report["seo"]["pages"]["/products/ax-100/"], 100)

    def test_scores_round_halves_up_so_they_can_be_checked_by_hand(self):
        self.assertEqual([site_score.half_up(v) for v in (92.5, 87.5, 92.4, 0.5)], [93, 88, 92, 1])
        about = self.root / "about/index.html"
        about.write_text(about.read_text(encoding="utf-8").replace(
            "<h2>The workshop</h2>", '<img src="/img.png" width="1" height="1"><h2>The workshop</h2>'), encoding="utf-8")
        contact = self.root / "contact/index.html"
        contact.write_text(contact.read_text(encoding="utf-8").replace(
            "<title>Contact Acme Flow Controls Sales</title>", "<title>About Acme Flow Controls Factory</title>"), encoding="utf-8")
        report = self.run_audit()
        self.assertEqual((report["seo"]["page_average"], report["seo"]["site_penalty"]), (98.0, 5))
        self.assertEqual(report["seo"]["score"], 93)

    def test_a_small_site_is_not_marked_down_hard_for_optional_files(self):
        self.assertTrue(self.run_audit()["ready"])
        (self.root / "sitemap.xml").unlink()
        (self.root / "robots.txt").unlink()
        about = self.root / "about/index.html"
        about.write_text(re.sub(r'<script type="application/ld\+json">.*?</script>', "", about.read_text(encoding="utf-8")), encoding="utf-8")
        report = self.run_audit()
        self.assertEqual([m for m in self.messages(report) if m[0] != "minor"], [],
                         "no sitemap, no robots.txt and no JSON-LD are advisory: none is needed for a page to be indexed")
        self.assertTrue(report["ready"])
        self.assertGreaterEqual(report["seo"]["score"], 95)

    def test_report_text_is_ascii_and_prints_on_a_console_that_cannot_encode_it(self):
        # Fixed text stays ASCII so that a legacy Windows console shows it as written.
        self.assertTrue(site_score.render(self.run_audit()).isascii())
        # A path the console cannot encode must not stop the run.
        odd = self.root / "caf\u00e9-\u9600" / "index.html"
        odd.parent.mkdir()
        odd.write_text(page("/caf\u00e9-\u9600/", "Unlisted page with a name outside ASCII", [CRUMB]), encoding="utf-8")
        done = subprocess.run(
            [sys.executable, "-B", str(SCRIPT), str(self.root), "--origin", ORIGIN, "--routes", str(self.routes)],
            capture_output=True, env={**os.environ, "PYTHONIOENCODING": "ascii"})
        self.assertEqual(done.stderr, b"")
        self.assertIn(b"Gate:", done.stdout)
        self.assertTrue(done.stdout.isascii())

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
