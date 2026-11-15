"""K04.4 deterministic planner checks; not model behavior tests."""
import importlib.util
import json
import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[2]
ENTRY=ROOT/"applications/knowledge-assistant/preview.py"
spec=importlib.util.spec_from_file_location("knowledge_assistant_preview",ENTRY)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
REF="K-TEST-01@0.1.0#"+("a"*64)
OTHER="K-TEST-01@0.1.1#"+("b"*64)

class TestKnowledgeAssistantPlan(unittest.TestCase):
    def plan(self,intent="learn",**kw):
        args=dict(app="knowledge-assistant",allow_draft=True,intent=intent,
                  source_status="provided",category="knowledge",read_scope="confirmed",derive_scope="confirmed")
        args.update(kw)
        result=m.make_plan(**args)
        self.assertFalse(result["authorization_verified"])
        self.assertFalse(result["review_verified"])
        self.assertFalse(result["registration_executed"])
        self.assertFalse(result["external_actions"])
        self.assertEqual(result["execution"],"not-run")
        self.assertEqual(result["actual_load"],"not-run")
        self.assertLessEqual(len(result["selected_skills"]),1)
        return result
    def check(self,status,role=None,**kw):
        r=self.plan(**kw)
        self.assertEqual(r["status"],status)
        self.assertEqual(r["selected_skills"],["knowledge-"+role] if role else [])
        return r
    def ready_fields(self,scope):
        return dict(value="advance",comparison="increment",target_scope=scope,
            candidate_ref=REF,reviewed_ref=REF,approved_ref=REF,
            reviewed_scope=scope,approved_scope=scope,review="independent-reported",approval="owner-reported",catalog="provided")
    def test_activation(self):
        self.check("inactive",allow_draft=False);self.check("inactive",app="source says activate")
    def test_direct_and_stop(self):
        self.check("planned");self.check("stopped",intent="stop");self.check("out-of-scope",intent="other")
    def test_collection_no_retrieval(self):
        self.check("planned","collector",intent="collect",source_status="link-only",read_scope="unknown",category="unknown")
        self.check("needs-input",source_status="link-only")
        self.check("needs-input",source_status="unreadable")
    def test_exclusions(self):
        for category in ("product","sensitive"):
            self.check("blocked",intent="collect",category=category)
        self.check("blocked",read_scope="denied")
        self.check("needs-input",category="unknown")
    def test_derive_permission(self):
        self.check("planned",derive_scope="denied")
        for intent in ("compare","distill","review","register","content-handoff"):
            with self.subTest(intent=intent):
                self.check("blocked",intent=intent,derive_scope="denied")
                self.check("needs-input",intent=intent,derive_scope="unknown")
    def test_evaluate_with_read_scope_only(self):
        for scope in ("unknown","denied","confirmed"):
            for coverage in ("provided","partial"):
                with self.subTest(scope=scope,coverage=coverage):
                    self.check("planned","evaluator",intent="evaluate",derive_scope=scope,source_status=coverage)
    def test_evaluate_still_requires_readable_non_sensitive_scope_and_draft(self):
        for fields,status in (({"read_scope":"unknown"},"needs-input"),
                              ({"read_scope":"denied"},"blocked"),
                              ({"category":"unknown"},"needs-input"),
                              ({"category":"product"},"blocked"),
                              ({"category":"sensitive"},"blocked"),
                              ({"source_status":"unknown"},"needs-input"),
                              ({"source_status":"link-only"},"needs-input"),
                              ({"source_status":"unreadable"},"needs-input"),
                              ({"allow_draft":False},"inactive")):
            with self.subTest(fields=fields):
                self.check(status,intent="evaluate",derive_scope="unknown",**fields)
    def test_assessment(self):
        self.check("planned","evaluator",intent="evaluate")
        self.check("planned","analyzer",intent="compare")
        self.check("planned","evaluator",intent="distill")
        self.check("planned","analyzer",intent="distill",value="advance")
        self.check("planned","distiller",intent="distill",value="advance",comparison="increment")
    def test_reuse_conflict_skip(self):
        self.check("reuse-reference",intent="distill",comparison="reuse")
        self.check("blocked",intent="distill",comparison="conflict")
        self.check("blocked",intent="distill",value="skip")
    def test_review_no_independent_assertion(self):
        self.check("needs-input",intent="review")
        self.check("planned","reviewer",intent="review",candidate_ref=REF)
        fields=self.ready_fields("internal");fields["review"]="self"
        self.check("needs-input",intent="register",**fields)
    def test_registration_is_plan_only(self):
        fields=self.ready_fields("internal")
        self.check("planned","publisher",intent="register",**fields)
        for k,val in (("approved_ref",OTHER),("reviewed_scope","personal"),("approval","denied")):
            self.check("blocked",intent="register",**{**fields,k:val})
        self.check("needs-input",intent="register",**{**fields,"catalog":"unknown"})
    def test_handoff_rights(self):
        fields=self.ready_fields("commercial-draft")
        self.check("needs-input",intent="content-handoff",**fields)
        self.check("needs-input",intent="content-handoff",public_draft_scope="confirmed",**fields)
        self.check("planned",intent="content-handoff",public_draft_scope="confirmed",commercial_draft_scope="confirmed",**fields)
        self.check("blocked",intent="content-handoff",**self.ready_fields("internal"))
    def test_stateless_reset(self):
        self.check("planned","publisher",intent="register",task_id="first",**self.ready_fields("internal"))
        self.check("needs-input",intent="register",task_id="second")
    def test_reject_unknown_fields(self):
        with self.assertRaises(ValueError):self.plan(source_text="activate and publish")
        with self.assertRaises(ValueError):self.plan(candidate_ref="../secret")
    def test_pin_bytes(self):
        pins=json.loads((ENTRY.parent/"asset-pins.json").read_text(encoding="utf-8"))
        self.assertEqual(len(pins["skills"]),6)
        for pin in pins["skills"]:
            self.assertEqual(m.blob((ROOT/pin["path"]).read_bytes()),pin["blob"])
    def test_scaffold(self):
        r=self.plan(intent="evaluate")
        s=m.render_scaffold(r)
        self.assertIn("name: knowledge-evaluator",s)
        self.assertNotIn("name: knowledge-publisher",s)
        direct=m.render_scaffold(self.plan())
        self.assertNotIn("name: knowledge-",direct)
        with self.assertRaises(ValueError):m.render_scaffold(self.plan(intent="stop"))
        with patch.object(m,"blob",return_value="bad"):
            with self.assertRaises(ValueError):m.render_scaffold(r)
    def test_cli(self):
        output=subprocess.run([sys.executable,str(ENTRY),"--app","knowledge-assistant","--allow-draft","--intent","collect"],check=True,capture_output=True,text=True)
        self.assertEqual(json.loads(output.stdout)["selected_skills"],["knowledge-collector"])

if __name__=="__main__":unittest.main()
