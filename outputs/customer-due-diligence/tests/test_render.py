import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from render import markdown, deliver, prepare, validate_report
from jsonschema import ValidationError

class RendererTests(unittest.TestCase):
    def setUp(self):
        self.report=json.loads((ROOT/"examples/full.json").read_text(encoding="utf-8"))
    def test_markdown(self):
        text=markdown(self.report)
        self.assertIn("虚构示例",text)
        self.assertIn("公司可信度",text)
        self.assertIn("模块五：生成 PDF 报告",text)
        self.assertNotIn("{{",text)
    def test_schema_extra(self):
        self.report["extra"]=True
        with self.assertRaises(ValidationError):validate_report(self.report)
    def test_escape(self):
        self.report["fields"]["basic"]["company"]["value"]="B&R | <tag>"
        self.assertIn(r"B&R \| \<tag\>",markdown(self.report))
    def test_pdf(self):
        with tempfile.TemporaryDirectory() as temp:
            out=Path(temp)/"report"
            result=deliver(self.report,out)
            self.assertEqual(result["status"],"rendered-unreviewed")
            self.assertEqual(result["review"],"not-run")
            self.assertTrue((out/result["pdf"]).read_bytes().startswith(b"%PDF"))
            self.assertTrue((out/result["markdown"]).is_file())
    def test_no_overwrite(self):
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaises(FileExistsError):deliver(self.report,Path(temp))
    def test_missing_font(self):
        with tempfile.TemporaryDirectory() as temp:
            result=deliver(self.report,Path(temp)/"report",Path(temp)/"missing.ttf")
            self.assertEqual(result["status"],"blocked")
            self.assertIsNone(result["pdf"])
    def test_prepare_no_mutation(self):
        old=copy.deepcopy(self.report)
        self.assertEqual(prepare(self.report)["pdf"]["status"],"pending")
        self.assertEqual(self.report,old)
