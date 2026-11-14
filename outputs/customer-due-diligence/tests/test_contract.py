import copy
import json
import sys
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from validate import check, CAT
class ContractTests(unittest.TestCase):
    def setUp(self):
        self.report=json.loads((ROOT/"examples/full.json").read_text(encoding="utf-8"))
    def test_full(self):
        self.assertTrue(check(self.report))
    def test_missing_field(self):
        del self.report["fields"]["basic"]["company"]
        with self.assertRaises(ValueError):check(self.report)
    def test_unknown_evidence(self):
        self.report["fields"]["basic"]["company"]["evidence"]=["fake"]
        with self.assertRaises(ValueError):check(self.report)
    def test_no_score(self):
        self.report["scores"]["followup"]["total"]=4
        with self.assertRaises(ValueError):check(self.report)
    def test_priority_blocked(self):
        self.report["fields"]["summary"]["priority"]["value"]="立即重点跟进"
        with self.assertRaises(ValueError):check(self.report)
    def test_route_skip(self):
        self.report["route"]="inquiry_only"
        with self.assertRaises(ValueError):check(self.report)
    def test_pdf_claim(self):
        self.report["pdf"]["status"]="rendered-reviewed"
        with self.assertRaises(ValueError):check(self.report)
    def test_template_order(self):
        template=(ROOT/"templates/report.md").read_text(encoding="utf-8")
        indices=[template.index("## "+s["title"]) for s in CAT["sections"]]
        self.assertEqual(indices,sorted(indices))
        for g in CAT["groups"]:
            for f in g["fields"]:
                self.assertIn("{{"+g["id"]+"."+f["id"]+"}}",template)
