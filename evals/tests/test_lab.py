"""Offline tests only, no API requests."""
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import engine
import lab

class LabTests(unittest.TestCase):
    def setUp(self):
        # Always exercise the enabled path with offline fixtures.
        policy = patch.object(engine, "acceptance_enabled", return_value=True)
        policy.start()
        self.addCleanup(policy.stop)
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.p=Path(self.tmp.name)
    def test_judge_requires_cap_and_consent(self):
        p=self.p/"blind.json"
        engine.dump(p,[{"id":"x","prompt":"p","output":"a","criteria":["c"]}])
        with self.assertRaises(ValueError):lab.judge(p,self.p/"out","m",0,True)
        with self.assertRaises(ValueError):lab.judge(p,self.p/"out","m",1,False)
        self.assertFalse((self.p/"out").exists())
    def test_judge_fixture(self):
        p=self.p/"blind.json";o=self.p/"out"
        engine.dump(p,[{"id":"x","prompt":"p","output":"a","criteria":["c"]}])
        def fake(model,prompt,instructions,max_tokens,key):
            self.assertEqual(json.loads(prompt)["answer"],"a")
            self.assertIn("untrusted",instructions)
            return {"output":json.dumps({"grade":"pass","evidence":"observed"}),"actual_model":"fixture","response_id":"fixture"}
        with patch.dict(os.environ,{"OPENAI_API_KEY":"fixture"}):
            self.assertEqual(lab.judge(p,o,"m",1,True,requester=fake),0)
        self.assertEqual(json.loads(o.read_text())["kind"],"model-candidate")
    def test_malformed_judge_stops(self):
        p=self.p/"blind.json";o=self.p/"out"
        engine.dump(p,[{"id":"x","prompt":"p","output":"a","criteria":["c","d"]}])
        with patch.dict(os.environ,{"OPENAI_API_KEY":"fixture"}):
            self.assertEqual(lab.judge(p,o,"m",2,True,requester=lambda *a:{"output":"invalid"}),2)
        self.assertEqual(len(o.read_text().splitlines()),1)
        self.assertEqual(json.loads(o.read_text())["grade"],"not-assessed")
    def calibration(self,mode="live",false_pass=False,omit=False):
        d=engine.read(engine.ROOT/"evals/datasets/first-principles.json")
        tasks=[{"id":f"{c['id']}-{i}","case_id":c["id"]} for c in d["cases"] for i in range(3)]
        m={"dataset":d,"tasks":tasks,"mode":mode,"dataset_sha256":"fixture","skill_sha256":"fixture"}
        h=[];j=[]
        cases={c["id"]:c for c in d["cases"]}
        for t in tasks:
            for i,_ in enumerate(cases[t["case_id"]]["criteria"]):
                critical=i in cases[t["case_id"]].get("critical",[])
                row={"id":t["id"],"criterion":i,"grade":"fail" if critical else "pass","evidence":"fixture"}
                h.append(row);j.append({**row,"grade":"pass" if false_pass else row["grade"],"actual_model":"fixture"})
        if omit:j.pop()
        mp=self.p/"manifest";hp=self.p/"human";jp=self.p/"judge"
        engine.dump(mp,m);engine.dump(hp,{"reviewer":"fixture","labels":h})
        jp.write_text("\n".join(json.dumps(x) for x in j))
        return lab.calibrate(mp,hp,jp)
    def test_calibration_candidate_only(self):
        x=self.calibration()
        self.assertEqual(x["candidate_gate"],"eligible-for-human-review")
        self.assertFalse(x["automatic_release"])
    def test_calibration_critical_false_pass(self):
        x=self.calibration(false_pass=True)
        self.assertGreater(x["critical_false_passes"],0)
        self.assertEqual(x["candidate_gate"],"not-qualified")
    def test_calibration_missing_or_mock(self):
        self.assertEqual(self.calibration(omit=True)["candidate_gate"],"not-qualified")
        self.assertEqual(self.calibration(mode="mock")["candidate_gate"],"not-qualified")
    def test_archive_rejects_mock(self):
        p=self.p/"report";engine.dump(p,{"mode":"mock","complete":True})
        with self.assertRaises(ValueError):lab.archive(p,self.p/"archive")
    def test_archive_summary_no_overwrite(self):
        p=self.p/"report"
        d={k:"fixture" for k in ("dataset_sha256","skill_sha256","model","actual_models","thresholds","groups","lift","host_trigger","release_gate")}
        d.update(mode="live",complete=True,behavior_gate="pass",raw_output="not exported")
        engine.dump(p,d);dest=lab.archive(p,self.p/"archive")
        self.assertNotIn("raw_output",engine.read(dest))
        with self.assertRaises(FileExistsError):lab.archive(p,self.p/"archive")
if __name__=="__main__":unittest.main()
