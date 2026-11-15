import copy
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
P=Path(__file__).resolve().parents[1]/"knowledge_value_chain"
sys.path.insert(0,str(P))
import content_product as c
from content_product_demo import demo

class ContentProductTests(unittest.TestCase):
    def setUp(self):
        self.r=demo()
    def build(self,**kwargs):
        return c.content(self.r["bridge_report"],{**self.r["content_request"],**kwargs})
    def prod(self,**kwargs):
        return c.product(self.r["content_pack"],{**self.r["product_request"],**kwargs})
    def test_full_chain(self):
        r=self.r
        self.assertEqual(r["bridge_report"]["status"],"draft-ready")
        self.assertEqual(r["content_pack"]["knowledge_sha256"],r["bridge_report"]["knowledge_draft"]["asset_sha256"])
        self.assertEqual(r["product"]["content_sha256"],r["content_pack"]["content_sha256"])
        self.assertEqual(r["feedback"]["calculation"]["net_after_time_cost"],"40")
        self.assertEqual(r["feedback"]["calculation"]["paid_conversion"],"0.2")
        self.assertTrue(r["feedback"]["thresholds_met"])
        self.assertFalse(r["feedback"]["actual_monetization_verified"])
        self.assertTrue(r["product"]["not_for_sale"])
        self.assertIn("不可出售",c.product_markdown(r["product"]))
        self.assertEqual(r["feedback"]["improvement_candidates"][0]["status"],"review-candidate")
        for channel in c.CHANNELS:
            self.assertIn("草稿",c.markdown(r["content_pack"],channel))
    def test_pending(self):
        self.assertIsNone(self.r["pending"]["calculation"])
        self.assertEqual(self.r["pending"]["status"],"pending")
    def test_opt_in(self):
        with self.assertRaises(ValueError):self.build(allow_draft=False)
    def test_report_mismatch(self):
        with self.assertRaises(ValueError):self.build(report_sha256="bad")
    def test_scope_mismatch(self):
        for k,v in (("rights",False),("review","self"),("owner","unknown"),("use","internal"),("cohort","owner-reported"),("artifact_sha256","bad"),("non_sensitive",False),("owner_ref","SYN-REVIEW")):
            with self.subTest(k=k),self.assertRaises(ValueError):
                self.build(scope={**self.r["content_request"]["scope"],k:v})
    def test_asset_mutated(self):
        br=copy.deepcopy(self.r["bridge_report"])
        br["knowledge_draft"]["claims"][0]["statement"]="new claim"
        with self.assertRaises(ValueError):c.content(br,{**self.r["content_request"],"report_sha256":c.digest(br)})
    def test_source_provenance(self):
        br=copy.deepcopy(self.r["bridge_report"])
        br["source"]["text_sha256"]="a"*64
        with self.assertRaises(ValueError):c.content(br,{**self.r["content_request"],"report_sha256":c.digest(br)})
    def test_claim_refs(self):
        for refs in ([3],[True],[],[1,1]):
            f=copy.deepcopy(self.r["content_request"]["formats"]);f["wechat"]["sections"][0]["claims"]=refs
            with self.subTest(refs=refs),self.assertRaises(ValueError):self.build(formats=f)
    def test_coverage(self):
        f=copy.deepcopy(self.r["content_request"]["formats"]);f["wechat"]["sections"].pop()
        with self.assertRaises(ValueError):self.build(formats=f)
    def test_product_scope(self):
        with self.assertRaises(ValueError):self.prod(scope=self.r["content_request"]["scope"])
    def test_content_tamper(self):
        pack=copy.deepcopy(self.r["content_pack"]);pack["topic"]="changed"
        with self.assertRaises(ValueError):c.product(pack,self.r["product_request"])
    def test_wrong_format(self):
        with self.assertRaises(ValueError):self.prod(format="course")
    def test_experiment(self):
        e=self.r["product_request"]["experiment"]
        for k,v in (("min_paid",0),("min_qualified",1),("end","2026-10-01"),("currency","ABC")):
            with self.subTest(k=k),self.assertRaises(ValueError):self.prod(experiment={**e,k:v})
    def test_feedback_scope(self):
        prod,obs=self.r["product"],self.r["observation"]
        for k,v in (("cohort_id","other"),("product_sha256","bad"),("start","2026-11-02"),("evidence_refs",["X","X"])):
            with self.subTest(k=k),self.assertRaises(ValueError):c.assess(prod,{**obs,k:v})
    def test_feedback_metrics(self):
        obs=self.r["observation"]
        for k,v in (("evidence_type","owner-reported"),("currency","USD"),("fees",-1),("gross_revenue","NaN"),("paid_orders",100)):
            with self.subTest(k=k),self.assertRaises(ValueError):c.assess(self.r["product"],{**obs,"metrics":{**obs["metrics"],k:v}})
    def test_qualitative_gate(self):
        obs=self.r["observation"]; signal={**obs["qualitative"][0],"evidence_ref":"UNKNOWN"}
        with self.assertRaises(ValueError):c.assess(self.r["product"],{**obs,"qualitative":[signal]})
    def test_zero_observed_not_missing(self):
        obs=self.r["observation"]
        m={**obs["metrics"],"views":0,"interactions":0,"qualified_needs":0,"paid_orders":0,"gross_revenue":0,"refunds":0}
        out=c.assess(self.r["product"],{**obs,"metrics":m})
        self.assertFalse(out["thresholds_met"]);self.assertIsNone(out["calculation"]["paid_conversion"])
        self.assertEqual(out["recommendation"],"revise-or-stop")
    def test_observation_no_publication(self):
        self.assertFalse(self.r["content_pack"]["published"])
        self.assertFalse(self.r["content_pack"]["independent_review_verified"])
        self.assertFalse(self.r["feedback"]["pre_registration_verified"])
    def test_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); out=root/"demo"
            cp=subprocess.run([sys.executable,str(P/"content_product_demo.py"),"--out",str(out)],capture_output=True)
            self.assertEqual(cp.returncode,0,cp.stderr)
            self.assertTrue((out/"douyin.md").exists());self.assertTrue((out/"checklist.md").exists())
            payload=root/"feedback.json";payload.write_text(json.dumps({"product":self.r["product"],"observation":None}))
            command=[sys.executable,str(P/"content_product.py"),"feedback","--input",str(payload),"--out",str(root/"pending")]
            self.assertEqual(subprocess.run(command,capture_output=True).returncode,2)
            command.append("--confirm-local-read")
            self.assertEqual(subprocess.run(command,capture_output=True).returncode,0)
            self.assertEqual(subprocess.run(command,capture_output=True).returncode,2)
if __name__=="__main__":unittest.main()
