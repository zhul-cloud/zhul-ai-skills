import json
import tempfile
import unittest
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
import engine

class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)
        self.src=self.root/"input.txt"
        self.src.write_text("Company: Example Automation Ltd.\nPlease quote PLC.",encoding="utf-8")
        self.run=self.root/"run"
        self.fixture=engine.OUTPUT/"examples/full.json"
    def start_run(self):
        return engine.start("text",self.src,self.run,True)
    def approve(self):
        self.start_run()
        return engine.approve_input(self.run,"fixture operator",True)
    def imported(self):
        self.approve()
        return engine.import_report(self.run,self.fixture,True)
    def test_draft_opt_in(self):
        with self.assertRaises(ValueError):engine.start("text",self.src,self.run)
        self.assertFalse(self.run.exists())
    def test_input_gate(self):
        self.start_run()
        with self.assertRaises(ValueError):engine.approve_input(self.run,"operator")
        self.assertEqual(engine.read(self.run/"state.json")["stage"],"needs-input-review")
    def test_handoff(self):
        state=self.approve()
        packet=engine.read(self.run/"handoff.json")
        self.assertEqual(state["stage"],"awaiting-report")
        self.assertEqual([x["skill"] for x in packet["steps"]],["customer-research","customer-qualification"])
        self.assertEqual(packet["execution"],"not-run")
    def test_tampered_input(self):
        self.start_run()
        (self.run/"intake/input.json").write_text("{}",encoding="utf-8")
        with self.assertRaises(ValueError):engine.approve_input(self.run,"operator",True)
    def test_insufficient(self):
        self.src.write_text("?",encoding="utf-8")
        self.start_run()
        with self.assertRaises(ValueError):engine.approve_input(self.run,"operator",True)
    def test_report_confirmation(self):
        self.approve()
        with self.assertRaises(ValueError):engine.import_report(self.run,self.fixture)
    def test_wrong_route(self):
        self.approve();d=engine.read(self.fixture);d["route"]="company_only"
        path=self.root/"wrong.json";engine.write(path,d)
        with self.assertRaises(ValueError):engine.import_report(self.run,path,True)
    def test_wrong_company(self):
        self.approve();d=engine.read(self.fixture);d["fields"]["basic"]["company"]["value"]="Other Ltd."
        path=self.root/"wrong.json";engine.write(path,d)
        with self.assertRaises(ValueError):engine.import_report(self.run,path,True)
    def test_policy_escalation(self):
        self.approve();d=engine.read(self.fixture);d["policy_status"]="approved"
        path=self.root/"wrong.json";engine.write(path,d)
        with self.assertRaises(ValueError):engine.import_report(self.run,path,True)
    def test_out_of_order(self):
        self.start_run()
        with self.assertRaises(ValueError):engine.render(self.run)
    def test_render_and_receipt(self):
        self.imported()
        state=engine.render(self.run)
        self.assertEqual(state["stage"],"rendered-unreviewed")
        with self.assertRaises(ValueError):engine.review_report(self.run,"fixture")
        state=engine.review_report(self.run,"fixture-only",True)
        self.assertEqual(state["stage"],"reviewed")
        self.assertEqual(engine.read(self.run/"review.json")["execution"],"manual-not-verified")
    def test_missing_font(self):
        self.imported()
        state=engine.render(self.run,self.root/"missing.ttf")
        self.assertEqual(state["stage"],"render-blocked")
        with self.assertRaises(ValueError):engine.review_report(self.run,"fixture",True)
    def test_tampered_pdf(self):
        self.imported();engine.render(self.run)
        result=engine.read(self.run/"delivery/delivery.json")
        (self.run/"delivery"/result["pdf"]).write_bytes(b"changed")
        with self.assertRaises(ValueError):engine.review_report(self.run,"fixture",True)
