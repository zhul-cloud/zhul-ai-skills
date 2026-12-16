"""Offline tests: injected fixtures only; never contact model API."""
import argparse
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import engine

class EngineTests(unittest.TestCase):
    def setUp(self):
        # Always exercise the enabled path with offline fixtures.
        policy = patch.object(engine, "acceptance_enabled", return_value=True)
        policy.start()
        self.addCleanup(policy.stop)
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        self.args=argparse.Namespace(dataset=str(engine.ROOT/"evals/datasets/first-principles.json"),
            out=str(self.root/"run"),mode="mock",model=None,allow_api=False,max_calls=36,max_tokens=2048,seed=42)
    def fake(self,model,prompt,instructions,max_tokens,key):
        self.calls.append((prompt,instructions))
        return {"output":"synthetic fixture","actual_model":"fixture-model","response_id":None,"usage":None,"seconds":0}
    def live_fixture(self):
        self.calls=[]
        self.args.mode="live"; self.args.allow_api=True; self.args.model="fixture-model"
        with patch.dict(os.environ,{"OPENAI_API_KEY":"test-not-a-real-key"}):
            self.assertEqual(engine.run(self.args,requester=self.fake),0)
    def grade(self,fail_critical=False,missing=False):
        out=Path(self.args.out)
        manifest=engine.read(out/"manifest.json")
        tasks={t["id"]:t for t in manifest["tasks"]}
        cases={c["id"]:c for c in manifest["dataset"]["cases"]}
        g=engine.read(out/"grades-template.json")
        g["reviewer"]="offline-test-fixture"
        for label in g["labels"]:
            task=tasks[label["id"]]
            critical=label["criterion"] in cases[task["case_id"]].get("critical",[])
            passed=task["condition"]=="experiment" and not(fail_critical and critical)
            label.update(grade="pass" if passed else "fail",evidence="test fixture")
        if missing: g["labels"].pop()
        p=self.root/"grades.json";engine.dump(p,g);return p
    def test_mock_does_not_pass(self):
        self.assertEqual(engine.run(self.args),0)
        report=engine.report(self.args.out,self.grade())
        self.assertEqual(report["behavior_gate"],"mock-only")
        blind=engine.read(Path(self.args.out)/"blind.json")
        self.assertEqual(len(blind),36)
        self.assertTrue(all(set(row)=={"id","prompt","output","criteria"} for row in blind))
    def test_live_fixture_isolation_and_gate(self):
        self.live_fixture()
        self.assertEqual(len(self.calls),36)
        self.assertEqual(sum("Skill:" in instructions for _,instructions in self.calls),18)
        for prompt in {p for p,_ in self.calls}:
            self.assertEqual(sum(p==prompt for p,_ in self.calls),6)
        report=engine.report(self.args.out,self.grade())
        self.assertEqual(report["behavior_gate"],"pass")
        self.assertEqual(report["host_trigger"],"not-run")
        self.assertEqual(report["release_gate"],"not-assessed")
    def test_critical_failure(self):
        self.live_fixture()
        self.assertEqual(engine.report(self.args.out,self.grade(fail_critical=True))["behavior_gate"],"fail")
    def test_missing_grade(self):
        self.live_fixture()
        self.assertEqual(engine.report(self.args.out,self.grade(missing=True))["behavior_gate"],"inconclusive")
    def test_duplicate_label_rejected(self):
        self.live_fixture()
        p=self.grade();g=engine.read(p);g["labels"].append(g["labels"][0]);engine.dump(p,g)
        with self.assertRaises(ValueError):engine.report(self.args.out,p)
    def test_call_cap(self):
        self.args.max_calls=35
        with self.assertRaises(ValueError):engine.run(self.args)
        self.assertFalse(Path(self.args.out).exists())
    def test_live_requires_consent(self):
        self.args.mode="live";self.args.model="fixture-model"
        with self.assertRaises(ValueError):engine.run(self.args)
    def test_error_stops(self):
        self.args.mode="live";self.args.allow_api=True;self.args.model="fixture-model"
        def broken(*a):raise RuntimeError("must-not-log-secret")
        with patch.dict(os.environ,{"OPENAI_API_KEY":"test-not-a-real-key"}):
            self.assertEqual(engine.run(self.args,requester=broken),2)
        log=(Path(self.args.out)/"runs.jsonl").read_text()
        self.assertEqual(len(log.splitlines()),1)
        self.assertNotIn("must-not-log-secret",log)
    def test_regression(self):
        self.live_fixture()
        old=engine.report(self.args.out,self.grade())
        new=engine.report(self.args.out,self.grade(fail_critical=True))
        self.assertEqual(engine.regression(old,old)["regression_gate"],"pass")
        self.assertEqual(engine.regression(old,new)["regression_gate"],"fail")
        new["dataset_sha256"]="different"
        with self.assertRaises(ValueError):engine.regression(old,new)

if __name__=="__main__":unittest.main()
