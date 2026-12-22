import contextlib
import copy
import importlib.util
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parents[1]
EXAMPLE = HERE / "examples" / "minimal"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


validate = load("b2b_site_output_validate", HERE / "validate.py")
site_score = load("b2b_site_output_scorer", ROOT / "skills/domain/site-seo-geo-audit/scripts/site_score.py")
SCHEMA = json.loads((HERE / "output-schema.json").read_text(encoding="utf-8"))
ROUTES = json.loads((EXAMPLE / "routes.json").read_text(encoding="utf-8"))


def bad_routes():
    cases = {}
    r = copy.deepcopy(ROUTES); r = [x for x in r if x["kind"] != "home"]; cases["no home"] = r
    r = copy.deepcopy(ROUTES); r[-1]["indexable"] = True; cases["indexable thank-you"] = r
    r = copy.deepcopy(ROUTES); del r[-1]["indexable"]; cases["thank-you without indexable"] = r
    r = copy.deepcopy(ROUTES); r[1]["path"] = "products/ax-100"; cases["path without slashes"] = r
    r = copy.deepcopy(ROUTES); r[1]["path"] = "/Products/AX-100/"; cases["uppercase path"] = r
    r = copy.deepcopy(ROUTES); r[1]["kind"] = "landing"; cases["unknown kind"] = r
    r = copy.deepcopy(ROUTES); r[2]["kind"] = "home"; cases["two homes"] = r
    return cases


class OutputContractTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name) / "delivery"
        shutil.copytree(EXAMPLE, self.root)

    def test_example_meets_the_contract(self):
        self.assertEqual(validate.check_delivery(EXAMPLE), [])

    def test_example_has_no_blocker_under_the_scorer(self):
        report = site_score.audit(EXAMPLE / "dist", "https://example.test", site_score.load_routes(EXAMPLE / "routes.json"))
        self.assertTrue(report["ready"])
        self.assertEqual(report["findings"], [])

    def test_bad_manifests_are_rejected(self):
        for name, routes in bad_routes().items():
            with self.subTest(name):
                self.assertTrue(validate.check_routes(routes))
        duplicate = copy.deepcopy(ROUTES) + [copy.deepcopy(ROUTES[1])]
        self.assertTrue(any("repeats" in p for p in validate.check_routes(duplicate)))
        for not_a_manifest in ([], {}, "x", [1]):
            self.assertTrue(validate.check_routes(not_a_manifest))

    def test_extra_keys_and_lang_are_allowed(self):
        routes = copy.deepcopy(ROUTES)
        routes[1].update({"question": "What are the specifications?", "lang": "en"})
        self.assertEqual(validate.check_routes(routes), [])

    def test_manifest_and_files_must_agree(self):
        (self.root / "dist/about/index.html").unlink()
        self.assertTrue(any("/about/" in p for p in validate.check_delivery(self.root)))
        extra = self.root / "dist/landing/index.html"
        extra.parent.mkdir()
        extra.write_text("<!doctype html><title>x</title>", encoding="utf-8")
        self.assertTrue(any("/landing/" in p and "not in routes.json" in p for p in validate.check_delivery(self.root)))

    def test_site_level_files_are_required(self):
        for name in validate.SITE_FILES:
            with self.subTest(name):
                target = self.root / "dist" / name
                kept = target.read_bytes()
                target.unlink()
                self.assertIn(f"dist/{name} is missing", validate.check_delivery(self.root))
                target.write_bytes(kept)

    def test_delivery_notes_sections_and_order(self):
        notes = self.root / "delivery-notes.md"
        text = notes.read_text(encoding="utf-8")
        self.assertEqual(validate.check_notes((HERE / "templates/delivery-notes.md").read_text(encoding="utf-8")), [])
        notes.write_text(text.replace("## 未验证事项", "## 其他"), encoding="utf-8")
        self.assertIn("delivery-notes.md has no section '未验证事项'", validate.check_delivery(self.root))
        swapped = text.replace("## 事实表", "## X").replace("## 路由清单", "## 事实表").replace("## X", "## 路由清单")
        notes.write_text(swapped, encoding="utf-8")
        self.assertIn("delivery-notes.md sections are out of order", validate.check_delivery(self.root))

    def test_notes_and_manifest_stay_outside_dist(self):
        shutil.copy(self.root / "delivery-notes.md", self.root / "dist/delivery-notes.md")
        self.assertTrue(any("beside dist" in p for p in validate.check_delivery(self.root)))

    def test_missing_parts_are_reported(self):
        (self.root / "routes.json").unlink()
        (self.root / "delivery-notes.md").unlink()
        problems = validate.check_delivery(self.root)
        self.assertIn("routes.json is missing", problems)
        self.assertIn("delivery-notes.md is missing", problems)

    def test_command_line_exit_codes(self):
        with contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(validate.main(["validate.py", str(EXAMPLE)]), 0)
            (self.root / "dist/robots.txt").unlink()
            self.assertEqual(validate.main(["validate.py", str(self.root)]), 1)
            self.assertEqual(validate.main(["validate.py"]), 2)
        self.assertIn("dist/robots.txt is missing", out.getvalue())

    def test_schema_and_validator_use_the_same_values(self):
        route = SCHEMA["$defs"]["route"]
        self.assertEqual(tuple(route["properties"]["kind"]["enum"]), validate.KINDS)
        self.assertEqual(route["properties"]["path"]["pattern"], validate.PATH.pattern)
        self.assertEqual(route["properties"]["lang"]["pattern"], validate.LANG.pattern)
        self.assertIn(validate.VERSION, SCHEMA["description"])
        self.assertIn("v" + validate.VERSION, (HERE / "output-spec.md").read_text(encoding="utf-8").splitlines()[0])

    def test_schema_agrees_with_the_validator_on_the_cases(self):
        try:
            import jsonschema
        except ImportError:
            self.skipTest("jsonschema is not installed; the schema itself was not exercised")
        check = jsonschema.Draft202012Validator(SCHEMA)
        jsonschema.Draft202012Validator.check_schema(SCHEMA)
        self.assertEqual(list(check.iter_errors({"routes": ROUTES})), [])
        for name, routes in bad_routes().items():
            with self.subTest(name):
                self.assertTrue(list(check.iter_errors({"routes": routes})))


if __name__ == "__main__":
    unittest.main()
