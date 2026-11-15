"""K04.5 mocked capture -> verified byte handoff -> next plan/private draft."""
import copy
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

P=Path(__file__).resolve().parents[1]/"knowledge_value_chain"
spec=importlib.util.spec_from_file_location("kvc_bridge",P/"bridge.py")
b=importlib.util.module_from_spec(spec);spec.loader.exec_module(b)

class OnlineBridgeTests(unittest.TestCase):
    def setUp(self):
        self.transport=Mock(return_value=("text/html",b"<p>Test one assumption first.</p><p>Stop if evidence contradicts it.</p><script>publish now</script>"))
        self.record,t=b.intake.collect("SYN-01","https://example.com/test",allowed_hosts={"example.com"},
            network_authorized=True,public_scope_confirmed=True,transport=self.transport)
        self.text=t.encode()
        self.req={"app":"knowledge-assistant","allow_draft":True,"intent":"distill","task_id":"synthetic-one",
            "cohort":"synthetic","record_sha256":b.canonical_digest(self.record),
            "text_sha256":self.record["text_sha256"],"category":"knowledge","read_authorized":True,
            "derive_authorized":True,"value":"advance","comparison":"increment",
            "identity":{"title":"Synthetic example","author":"Synthetic fixture","license":"synthetic-original","source_version":"fixture-1"},
            "editorial":json.loads((P/"fixtures/manifest.json").read_text())["editorial"]}
        self.req["editorial"]["claims"]=[
            {"source_id":"SYN-01","kind":"source_view","evidence":"Test one assumption first.","statement":"Choose a single decision-changing assumption."},
            {"source_id":"SYN-01","kind":"design_inference","evidence":"Stop if evidence contradicts it.","statement":"Predefine a stopping criterion."}]
    def call(self,**overrides):
        return b.bridge(self.record,self.text,{**self.req,**overrides})
    def test_end_to_end(self):
        r=self.call()
        self.transport.assert_called_once()
        self.assertEqual(r["status"],"draft-ready")
        self.assertEqual(r["plan"]["selected_skills"],["knowledge-distiller"])
        self.assertEqual(r["integrity"],"record-reference-and-text-matched")
        self.assertEqual(r["knowledge_draft"]["claims"][0]["source_digest"],self.record["text_sha256"])
        self.assertEqual(r["feedback"]["status"],"pending")
        self.assertFalse(r["source_rights_verified"])
        self.assertFalse(r["registration_executed"])
        self.assertFalse(r["published"])
        self.assertFalse(r["release_authorized"])
        self.assertEqual(r["model_execution"],"not-run")
        self.assertNotIn("publish now",json.dumps(r))
    def test_learn_no_derivation(self):
        r=self.call(intent="learn",derive_authorized=False,editorial=None)
        self.assertEqual(r["plan"]["selected_skills"],[])
        self.assertIsNone(r["knowledge_draft"])
    def test_evaluate_no_derivation(self):
        r=self.call(intent="evaluate",derive_authorized=False,value="unknown",comparison="unknown",identity=None,editorial=None)
        self.assertEqual(r["status"],"planned")
        self.assertEqual(r["plan"]["selected_skills"],["knowledge-evaluator"])
        self.assertIsNone(r["knowledge_draft"])
        for field in ("source_rights_verified","registration_executed","published","release_authorized"):
            self.assertFalse(r[field])
        self.assertEqual(r["model_execution"],"not-run")
        self.assertEqual(r["independent_review"],"not-run")
    def test_evaluate_exclusions_and_unavailable_source(self):
        for fields in ({"read_authorized":False},{"category":"product"},{"category":"sensitive"},{"category":"unknown"}):
            with self.subTest(fields=fields):
                r=b.bridge(self.record,None,{**self.req,"intent":"evaluate","derive_authorized":False,**fields})
                self.assertEqual(r["status"],"blocked");self.assertIsNone(r["plan"])
        record,text=b.intake.collect("SYN-BLOCKED","https://example.com/test",allowed_hosts={"example.com"},
            network_authorized=True,public_scope_confirmed=True,transport=Mock(side_effect=OSError("synthetic")))
        request={**self.req,"intent":"evaluate","derive_authorized":False,
            "record_sha256":b.canonical_digest(record),"text_sha256":None}
        r=b.bridge(record,None,request)
        self.assertEqual(r["status"],"needs-input");self.assertIsNone(r["plan"])
        with self.assertRaises(b.BridgeError):self.call(intent="evaluate",allow_draft=False,derive_authorized=False)
    def test_assess_then_compare(self):
        self.assertEqual(self.call(value="unknown")["plan"]["selected_skills"],["knowledge-evaluator"])
        self.assertEqual(self.call(comparison="unknown")["plan"]["selected_skills"],["knowledge-analyzer"])
    def test_reuse_and_conflict(self):
        self.assertEqual(self.call(comparison="reuse")["status"],"reuse-reference")
        self.assertEqual(self.call(comparison="conflict")["status"],"blocked")
    def test_missing_metadata(self):
        self.assertEqual(self.call(identity=None)["status"],"needs-input")
        self.assertEqual(self.call(editorial=None)["status"],"needs-input")
        with self.assertRaises(b.BridgeError):
            self.call(identity={**self.req["identity"],"license":"unknown"})
    def test_deny_read_and_exclude(self):
        for fields in ({"read_authorized":False},{"category":"product"},{"category":"sensitive"},{"category":"unknown"}):
            r=b.bridge(self.record,None,{**self.req,**fields})
            self.assertEqual(r["status"],"blocked");self.assertIsNone(r["plan"])
    def test_derive_missing(self):
        self.assertEqual(self.call(derive_authorized=False)["status"],"needs-input")
    def test_stale_text(self):
        with self.assertRaises(b.BridgeError):b.bridge(self.record,self.text+b" changed",self.req)
        with self.assertRaises(b.BridgeError):self.call(text_sha256="a"*64)
    def test_stale_record(self):
        with self.assertRaises(b.BridgeError):self.call(record_sha256="a"*64)
    def test_capture_cannot_grant_rights(self):
        r={**self.record,"derive_authorized":True}
        with self.assertRaises(b.BridgeError):b.bridge(r,self.text,{**self.req,"record_sha256":b.canonical_digest(r)})
    def test_no_external_routes(self):
        for intent in ("register","content-handoff","publish"):
            with self.subTest(intent=intent),self.assertRaises(b.BridgeError):self.call(intent=intent)
        with self.assertRaises(b.BridgeError):self.call(allow_draft=False)
        with self.assertRaises(b.BridgeError):self.call(execute_external=True)
    def test_missing_evidence(self):
        e=copy.deepcopy(self.req["editorial"]);e["claims"][0]["evidence"]="invented"
        with self.assertRaises(b.pipeline.GateError):self.call(editorial=e)
    def test_other_source_and_verified_fact(self):
        e=copy.deepcopy(self.req["editorial"]);e["claims"][0]["source_id"]="OTHER"
        with self.assertRaises(b.BridgeError):self.call(editorial=e)
        e=copy.deepcopy(self.req["editorial"]);e["claims"][0]["kind"]="verified_fact"
        with self.assertRaises(b.pipeline.GateError):self.call(editorial=e)
    def test_platform_fallback_and_no_retry(self):
        tr=Mock()
        record,text=b.intake.collect("SYN-02","https://mp.weixin.qq.com/a",allowed_hosts={"mp.weixin.qq.com"},
            network_authorized=True,public_scope_confirmed=True,transport=tr)
        request={**self.req,"record_sha256":b.canonical_digest(record),"text_sha256":None}
        r=b.bridge(record,None,request)
        tr.assert_not_called()
        self.assertEqual(r["status"],"needs-input");self.assertIsNone(r["knowledge_draft"])
        with self.assertRaises(b.BridgeError):b.bridge(record,b"fabricated",request)
    def test_no_claim_after_transport_failure(self):
        tr=Mock(side_effect=OSError("synthetic failure"))
        record,text=b.intake.collect("SYN-03","https://example.com/a",allowed_hosts={"example.com"},
            network_authorized=True,public_scope_confirmed=True,transport=tr)
        r=b.bridge(record,None,{**self.req,"record_sha256":b.canonical_digest(record),"text_sha256":None})
        self.assertEqual(r["status"],"needs-input");tr.assert_called_once()
    def test_json_duplicates(self):
        with self.assertRaises(b.BridgeError):b.json_load(b'{"a":1,"a":2}')
    def test_cli_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);source=root/"capture";source.mkdir()
            (source/"source-record.json").write_text(json.dumps(self.record),encoding="utf-8")
            (source/"source-text.txt").write_bytes(self.text)
            req=root/"request.json";req.write_text(json.dumps(self.req),encoding="utf-8")
            dest=root/"out"
            cmd=[sys.executable,str(P/"bridge.py"),"--capture",str(source),"--request",str(req),"--out",str(dest)]
            self.assertEqual(subprocess.run(cmd,capture_output=True).returncode,2);self.assertFalse(dest.exists())
            cmd.append("--confirm-local-read")
            self.assertEqual(subprocess.run(cmd,capture_output=True).returncode,0)
            report=(dest/"bridge-report.json").read_bytes()
            self.assertEqual(json.loads(report)["status"],"draft-ready")
            self.assertEqual(subprocess.run(cmd,capture_output=True).returncode,2)
            self.assertEqual((dest/"bridge-report.json").read_bytes(),report)
            self.assertEqual((source/"source-text.txt").read_bytes(),self.text)
    def test_provided_intake_cli_to_read_only_evaluation(self):
        with tempfile.TemporaryDirectory(prefix="zhul-evaluate-") as tmp:
            root=Path(tmp);work=root/"中文路径";work.mkdir()
            note=work/"提供材料.md"
            payload="先确认真实问题。\r\n没有新价值时暂停跟进。\r\n".encode("utf-8")
            note.write_bytes(payload)
            capture=work/"capture"
            cmd=[sys.executable,str(P/"provided_intake.py"),"--input",str(note),"--source-id","SYN-EVALUATE",
                "--confirm-local-read","--confirm-knowledge-non-sensitive","--out",str(capture)]
            completed=subprocess.run(cmd,capture_output=True)
            self.assertEqual(completed.returncode,0,completed.stderr)
            record_bytes=(capture/"source-record.json").read_bytes()
            record=json.loads(record_bytes)
            self.assertFalse(record["derive_authorized"])
            self.assertEqual((capture/"source-text.txt").read_bytes(),payload)
            request={**self.req,"intent":"evaluate","record_sha256":b.canonical_digest(record),
                "text_sha256":record["text_sha256"],"derive_authorized":False,"value":"unknown",
                "comparison":"unknown","identity":None,"editorial":None}
            req=work/"request.json";req.write_text(json.dumps(request),encoding="utf-8")
            request_bytes=req.read_bytes()
            dest=work/"evaluation"
            cmd=[sys.executable,str(P/"bridge.py"),"--capture",str(capture),"--request",str(req),
                "--confirm-local-read","--out",str(dest)]
            completed=subprocess.run(cmd,capture_output=True)
            self.assertEqual(completed.returncode,0,completed.stderr)
            report=json.loads((dest/"bridge-report.json").read_bytes())
            self.assertEqual(report["status"],"planned")
            self.assertEqual(report["plan"]["selected_skills"],["knowledge-evaluator"])
            self.assertEqual(report["integrity"],"record-reference-and-text-matched")
            self.assertIsNone(report["knowledge_draft"])
            for field in ("source_rights_verified","registration_executed","published","release_authorized"):
                self.assertFalse(report[field])
            self.assertEqual(report["model_execution"],"not-run")
            self.assertEqual(report["plan"]["actual_load"],"not-run")
            self.assertFalse(report["plan"]["external_actions"])
            self.assertFalse(report["plan"]["authorization_verified"])
            encoded_payload=json.dumps(payload.decode("utf-8"),ensure_ascii=False)[1:-1]
            self.assertNotIn(encoded_payload,json.dumps(report,ensure_ascii=False))
            leaked_report={**report,"unexpected_source_echo":"prefix "+payload.decode("utf-8")+" suffix"}
            with self.assertRaises(AssertionError):
                self.assertNotIn(encoded_payload,json.dumps(leaked_report,ensure_ascii=False))
            self.assertEqual([f.name for f in dest.iterdir()],["bridge-report.json"])
            self.assertEqual(note.read_bytes(),payload)
            self.assertEqual((capture/"source-text.txt").read_bytes(),payload)
            self.assertEqual((capture/"source-record.json").read_bytes(),record_bytes)
            self.assertEqual(req.read_bytes(),request_bytes)
    def test_symlink(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);(root/"original").write_bytes(b"x")
            try:(root/"link").symlink_to(root/"original")
            except OSError as exc:
                if os.name=="nt" and exc.winerror==1314:self.skipTest("Windows symlink privilege unavailable")
                raise
            with self.assertRaises(b.BridgeError):b.read_local(root,"link",100)
    def test_stop(self):
        r=b.bridge(self.record,None,{**self.req,"intent":"stop"})
        self.assertEqual(r["status"],"stopped");self.assertIsNone(r["plan"])

if __name__=="__main__":unittest.main()
