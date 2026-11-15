"""Integration regressions: trusted local use, no real source/model/receipts."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from io import BytesIO
from zipfile import ZipFile
P=Path(__file__).resolve().parents[1]/"knowledge_value_chain"
sys.path.insert(0,str(P))
import bridge as b
import content_product as cp
from content_product_demo import demo

class AcceptanceTests(unittest.TestCase):
    def test_provided_full_chain(self):
        r=demo(provided=True)
        s=r["bridge_report"]["source"]
        self.assertEqual(s["source_type"],"provided-text")
        self.assertIsNone(s["response_sha256_reported"])
        self.assertEqual(s["supplied_payload_sha256"],s["text_sha256"])
        self.assertEqual(r["feedback"]["calculation"]["net_after_time_cost"],"40")
        self.assertFalse(r["feedback"]["actual_monetization_verified"])
    def test_provided_cli_and_separate_stage_commands(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); initial=root/"original.md"
            initial.write_text("synthetic example",encoding="utf-8")
            capture=root/"capture"
            cmd=[sys.executable,str(P/"provided_intake.py"),"--input",str(initial),"--source-id","SYN-SOURCE","--out",str(capture)]
            self.assertEqual(subprocess.run(cmd,capture_output=True).returncode,2)
            self.assertFalse(capture.exists())
            x=subprocess.run(cmd+["--confirm-local-read","--confirm-knowledge-non-sensitive"],capture_output=True)
            self.assertEqual(x.returncode,0,x.stderr)
            record=json.loads((capture/"source-record.json").read_text())
            b.validate_record(record)
            self.assertEqual((capture/"source-text.txt").read_bytes(),initial.read_bytes())
            request={"app":"knowledge-assistant","allow_draft":True,"intent":"learn","task_id":"SYN-TASK",
                "cohort":"synthetic","record_sha256":b.canonical_digest(record),"text_sha256":record["text_sha256"],
                "category":"knowledge","read_authorized":True,"derive_authorized":False,"value":"unknown",
                "comparison":"unknown","identity":None,"editorial":None}
            req=root/"request.json";req.write_text(json.dumps(request))
            x=subprocess.run([sys.executable,str(P/"bridge.py"),"--capture",str(capture),"--request",str(req),
                "--confirm-local-read","--out",str(root/"bridge")],capture_output=True)
            self.assertEqual(x.returncode,0,x.stderr)
            self.assertEqual(json.loads((root/"bridge/bridge-report.json").read_text())["status"],"planned")
            r=demo(provided=True)
            last=None
            for stage,payload in [
                 ("content",{"bridge_report":r["bridge_report"],"request":r["content_request"]}),
                 ("product",{"content_pack":r["content_pack"],"request":r["product_request"]}),
                 ("feedback",{"product":r["product"],"observation":None})]:
                inp=root/(stage+".json");inp.write_text(json.dumps(payload))
                out=root/stage
                x=subprocess.run([sys.executable,str(P/"content_product.py"),stage,"--input",str(inp),
                    "--out",str(out),"--confirm-local-read"],capture_output=True)
                self.assertEqual(x.returncode,0,x.stderr)
                last=json.loads((out/"report.json").read_text())
                if stage=="content":self.assertEqual(last,r["content_pack"])
                if stage=="product":self.assertEqual(last,r["product"])
            self.assertEqual(last["status"],"pending")
    def test_output_in_repo_blocked(self):
        with self.assertRaises(ValueError):b.pipeline.check_output(P/"never-created-test-folder")
    def test_unknown_classification_and_license(self):
        fixture=json.loads((P/"fixtures/manifest.json").read_text())
        for changes in ({"category":"unknown"},{"category":"supplier"},{"license":"restricted"},{"license":"unknown"}):
            src={**fixture["sources"][0],**changes}
            rec,text=b.pipeline.intake(P/"fixtures",src)
            self.assertIn(rec["status"],("blocked","excluded"));self.assertIsNone(text)
    def test_mixed_cohort(self):
        fixture=json.loads((P/"fixtures/manifest.json").read_text())
        fixture["mode"]="owner-reported"
        fixture["feedback"]["evidence_type"]="owner-reported"
        with self.assertRaises(ValueError):b.pipeline.run(fixture,P/"fixtures")
    def test_metric_bound(self):
        for v in ("1e999999","0.00000001","NaN"):
            with self.assertRaises(ValueError):b.pipeline.decimal(v,"test")
    def test_xml_declarations(self):
        buf=BytesIO()
        with ZipFile(buf,"w") as z:z.writestr("word/document.xml",'<!DOCTYPE doc [<!ENTITY a "x">]><doc><t>&a;</t></doc>'.encode("utf-16"))
        with self.assertRaises((ValueError,UnicodeError)):b.pipeline.extract(buf.getvalue(),"docx")
    def test_provided_tamper(self):
        record=b.provided_record("SYN-A",b"synthetic")
        record["source_sha256"]="a"*64
        with self.assertRaises(ValueError):b.validate_record(record)
    def test_cohort_and_license_mismatch(self):
        rec=b.provided_record("SYN-A",b"synthetic")
        request={"app":"knowledge-assistant","allow_draft":True,"intent":"learn","task_id":"SYN-TASK",
          "cohort":"owner-reported","record_sha256":b.canonical_digest(rec),"text_sha256":rec["text_sha256"],
          "category":"knowledge","read_authorized":True,"derive_authorized":False,"value":"unknown","comparison":"unknown",
          "identity":{"title":"synthetic","author":"synthetic","license":"synthetic-original","source_version":"1"},"editorial":None}
        with self.assertRaises(ValueError):b.bridge(rec,b"synthetic",request)
if __name__=="__main__":unittest.main()
