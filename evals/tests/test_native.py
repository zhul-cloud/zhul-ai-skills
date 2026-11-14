"""Offline native experiment fixtures; not model results."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import engine
import native
class NativeTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.p=Path(self.tmp.name)
        self.dataset=engine.ROOT/"evals/datasets/first-principles.json"
    def make(self,phase="pilot"):
        packet=self.p/"packet"
        count=native.prepare(self.dataset,packet,"UI-model","Medium",phase)
        a=engine.read(packet/"responses-template.json");a["operator"]="fixture"
        for i,row in enumerate(a["records"]):
            row.update(session_id=str(i),date="fixture-date",settings_confirmed=True,output="synthetic fixture")
        return packet,a,count
    def test_pilot_and_full_counts(self):
        packet,a,count=self.make()
        self.assertEqual(count,12)
        self.assertEqual(native.prepare(self.dataset,self.p/"full","UI-model","Medium","full"),36)
        self.assertEqual((packet/"tasks.md").read_text().count("name: first-principles"),6)
    def test_import_and_report_exploratory(self):
        packet,a,count=self.make();answers=self.p/"answers";engine.dump(answers,a)
        out=self.p/"run";self.assertEqual(native.import_responses(packet,answers,out),12)
        g=engine.read(out/"grades-template.json");g["reviewer"]="fixture"
        m=engine.read(out/"manifest.json");arms={t["id"]:t["condition"] for t in m["tasks"]}
        for l in g["labels"]:l.update(grade="pass" if arms[l["id"]]=="experiment" else "fail",evidence="fixture")
        gp=self.p/"grades";engine.dump(gp,g)
        result=engine.report(out,gp)
        self.assertEqual(result["behavior_gate"],"native-pilot-only")
        self.assertEqual(result["host_trigger"],"not-run")
        self.assertEqual(result["provenance"],"native-user-reported")
    def test_phone_packet(self):
        out=self.p/"phone"
        self.assertEqual(native.phone_packet(out,"UI-model","Medium"),12)
        m=engine.read(out/"manifest.json")
        a=engine.read(out/"responses-template.json")
        self.assertEqual([t["id"] for t in m["tasks"]],[t["id"] for t in a["records"]])
        self.assertTrue(all(x["model"]=="UI-model" for x in a["records"]))
    def test_reject_reused_session(self):
        packet,a,_=self.make();a["records"][1]["session_id"]=a["records"][0]["session_id"]
        p=self.p/"answers";engine.dump(p,a)
        with self.assertRaises(ValueError):native.import_responses(packet,p,self.p/"out")
    def test_reject_incomplete(self):
        packet,a,_=self.make();a["records"].pop()
        p=self.p/"answers";engine.dump(p,a)
        with self.assertRaises(ValueError):native.import_responses(packet,p,self.p/"out")
    def test_reject_settings_deviation(self):
        packet,a,_=self.make();a["records"][0]["effort"]="different"
        p=self.p/"answers";engine.dump(p,a)
        with self.assertRaises(ValueError):native.import_responses(packet,p,self.p/"out")
if __name__=="__main__":unittest.main()
