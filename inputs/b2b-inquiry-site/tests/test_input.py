import copy
import datetime
import importlib.util
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("b2b_site_input_validate", HERE / "validate.py")
validate = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = validate
spec.loader.exec_module(validate)

FULL = json.loads((HERE / "examples/full.json").read_text(encoding="utf-8"))
MINIMAL = json.loads((HERE / "examples/minimal.json").read_text(encoding="utf-8"))
SCHEMA = json.loads((HERE / "input-schema.json").read_text(encoding="utf-8"))
AS_OF = datetime.date(2026, 1, 15)


def broken():
    """Fact sheets that are well-formed JSON but break one rule each."""
    cases = {}
    d = copy.deepcopy(MINIMAL); d["company"]["name"]["sources"] = ["S9"]; cases["unknown source"] = d
    d = copy.deepcopy(FULL); d["company"]["name"]["status"] = "confirmed"; cases["confirmed without a user statement"] = d
    d = copy.deepcopy(MINIMAL); d["products"][0]["facts"][1]["value"] = "7 days"; cases["unknown with a value"] = d
    d = copy.deepcopy(MINIMAL); d["company"]["name"]["value"] = None; cases["confirmed without a value"] = d
    d = copy.deepcopy(FULL); d["products"][0]["facts"][3]["candidates"].pop(); cases["conflict with one candidate"] = d
    d = copy.deepcopy(FULL); d["certifications"][0]["valid_until"] = None; cases["valid certificate without a date"] = d
    d = copy.deepcopy(FULL); d["customers"][0]["scope"] = None; cases["written consent without a scope"] = d
    d = copy.deepcopy(MINIMAL); d["site"]["inquiry"]["method"] = "chat"; cases["unknown inquiry method"] = d
    d = copy.deepcopy(MINIMAL); d["version"] = "9.9.9"; cases["wrong version"] = d
    d = copy.deepcopy(MINIMAL); d["company"]["name"]["status"] = "verified"; cases["unknown status"] = d
    return cases


class InputContractTest(unittest.TestCase):
    def test_examples_meet_the_contract(self):
        self.assertEqual(validate.check(FULL), [])
        self.assertEqual(validate.check(MINIMAL), [])

    def test_full_example_plan(self):
        plan = validate.plan(FULL, AS_OF)
        self.assertEqual(plan["decision"], "draft")
        self.assertEqual((plan["missing"], plan["ask"]), ([], []))
        picks = {c["where"]: c["use"] for c in plan["conservative"]}
        self.assertEqual(picks["products[0].facts[3]"], "每口径 50 只")
        self.assertEqual(picks["products[1].facts[1]"], '1/2"-3"')
        self.assertEqual(picks["products[1].facts[2]"], "每口径 30 只")
        # One side has no date, so the rule cannot choose and leaves it to the reader.
        self.assertIsNone(picks["products[0].facts[4]"])
        self.assertIsNone(picks["company.facts[5]"])
        excluded = {e["item"] for e in plan["excluded"]}
        self.assertEqual(excluded, {
            "ISO 9001:2015", "CE (PED 2014/68/EU)", "FDA 21 CFR 177.2600（密封件）", "API 6D",
            "Meridian Water Skids", "Kessler Anlagenbau", "images/hartwell-catalog-p14.png"})
        self.assertIn("company.name", plan["pending_confirmation"])
        self.assertNotIn("site.markets", plan["pending_confirmation"])

    def test_a_certificate_in_date_is_usable(self):
        plan = validate.plan(FULL, datetime.date(2025, 3, 1))
        self.assertNotIn("ISO 9001:2015", {e["item"] for e in plan["excluded"]})

    def test_minimum_conditions(self):
        self.assertEqual(validate.plan(MINIMAL, AS_OF)["decision"], "draft")
        for where in ("company", "site"):
            with self.subTest(where):
                d = copy.deepcopy(MINIMAL)
                target = d["company"]["name"] if where == "company" else d["site"]["origin"]
                target.update(value=None, status="unknown", sources=[])
                self.assertEqual(validate.check(d), [])
                plan = validate.plan(d, AS_OF)
                self.assertEqual(plan["decision"], "needs-input")
                self.assertEqual(len(plan["missing"]), 1)
        d = copy.deepcopy(MINIMAL)
        d["products"][0]["facts"] = [d["products"][0]["facts"][1]]
        self.assertEqual(validate.plan(d, AS_OF)["decision"], "needs-input")
        d["products"] = []
        self.assertEqual(validate.check(d), [])
        self.assertEqual(validate.plan(d, AS_OF)["decision"], "needs-input")

    def test_a_critical_conflict_asks_first(self):
        d = copy.deepcopy(FULL)
        d["products"][1]["facts"][1]["critical"] = True
        self.assertEqual(validate.check(d), [])
        plan = validate.plan(d, AS_OF)
        self.assertEqual(plan["decision"], "ask-first")
        self.assertEqual([a["where"] for a in plan["ask"]], ["products[1].facts[1]"])
        self.assertNotIn("products[1].facts[1]", {c["where"] for c in plan["conservative"]})

    def test_broken_fact_sheets_are_rejected(self):
        for name, doc in broken().items():
            with self.subTest(name):
                self.assertTrue(validate.check(doc))
        for not_a_sheet in ([], "x", {}, {"contract_id": validate.CONTRACT_ID, "version": validate.VERSION}):
            self.assertTrue(validate.check(not_a_sheet))

    def test_conflict_candidates_must_differ(self):
        d = copy.deepcopy(FULL)
        candidates = d["products"][0]["facts"][3]["candidates"]
        candidates[1]["value"] = candidates[0]["value"]
        self.assertTrue(any("say the same thing" in p for p in validate.check(d)))

    def test_schema_and_validator_use_the_same_values(self):
        defs, props = SCHEMA["$defs"], SCHEMA["properties"]
        self.assertEqual(tuple(defs["fact"]["properties"]["status"]["enum"]), validate.STATUSES)
        self.assertEqual(tuple(defs["source"]["properties"]["kind"]["enum"]), validate.SOURCE_KINDS)
        self.assertEqual(tuple(props["certifications"]["items"]["properties"]["state"]["enum"]), validate.CERT_STATES)
        self.assertEqual(tuple(props["customers"]["items"]["properties"]["consent"]["enum"]), validate.CONSENT)
        self.assertEqual(tuple(props["assets"]["items"]["properties"]["owner"]["enum"]), validate.OWNERS)
        self.assertEqual(tuple(props["site"]["properties"]["inquiry"]["properties"]["method"]["enum"]), validate.METHODS)
        self.assertEqual((props["contract_id"]["const"], props["version"]["const"]), (validate.CONTRACT_ID, validate.VERSION))
        self.assertIn("v" + validate.VERSION, (HERE / "input-spec.md").read_text(encoding="utf-8").splitlines()[0])

    def test_schema_accepts_the_examples_and_rejects_structural_errors(self):
        try:
            import jsonschema
        except ImportError:
            self.skipTest("jsonschema is not installed; the schema itself was not exercised")
        jsonschema.Draft202012Validator.check_schema(SCHEMA)
        check = jsonschema.Draft202012Validator(SCHEMA)
        for doc in (FULL, MINIMAL):
            self.assertEqual([e.message for e in check.iter_errors(doc)], [])
        cases = broken()
        # Source references and the user-statement rule need the whole document; the schema cannot express them.
        for name in set(cases) - {"unknown source", "confirmed without a user statement", "valid certificate without a date", "written consent without a scope"}:
            with self.subTest(name):
                self.assertTrue(list(check.iter_errors(cases[name])))


if __name__ == "__main__":
    unittest.main()
