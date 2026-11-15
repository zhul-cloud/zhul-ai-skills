"""Mocked native process boundary and offline CLI gates. Never contacts network."""
import importlib.util
from pathlib import Path
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
import json

HERE = Path(__file__).resolve().parents[1] / "knowledge_value_chain"
sys.path.insert(0,str(HERE))
try:
    import native_intake as native
finally:
    sys.path.remove(str(HERE))
URL = "https://mp.weixin.qq.com/s/SYNTHETIC-01"

class NativeToolTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.out = Path(self.tmp.name)/"capture"
        self.args = dict(url=URL, source_id="TEST-01", out=self.out, host="codex-local",
                         allow_draft=True, authorize_network=True, confirm_public_scope=True,
                         confirm_egress_review=True, confirm_knowledge_non_sensitive=True, confirm_native_capabilities=True)

    def run_fake(self, mode="partial"):
        def fake(argv, **kwargs):
            self.assertEqual(argv[:3], [sys.executable,"-I",str(native.ROOT/native.ENTRY)])
            self.assertEqual(argv[3],URL)
            self.assertEqual(argv[-1],str(self.out.resolve()))
            self.assertFalse(kwargs["shell"])
            self.assertEqual(kwargs["timeout"],30)
            if mode=="timeout":
                raise subprocess.TimeoutExpired(argv,30)
            rec, text = native.bridge.intake.collect("TEST-01",URL,allowed_hosts={"mp.weixin.qq.com"},
                network_authorized=True,public_scope_confirmed=True,enable_wechat=True,
                transport=lambda *_: ("text/html",b'<div id="js_content"><p>Example</p></div>' if mode!="blocked" else b'<title>captcha</title>'))
            self.out.mkdir()
            (self.out/"source-record.json").write_text(json.dumps(rec),encoding="utf-8")
            if text is not None:
                (self.out/"source-text.txt").write_text("changed" if mode=="tamper" else text,encoding="utf-8")
            return SimpleNamespace(returncode=0 if text is not None else 2)
        return native.invoke(**self.args,runner=fake)

    def test_native_partial(self):
        r=self.run_fake()
        self.assertEqual(r["status"],"partial")
        self.assertTrue(r["invocation_attempted"])
        self.assertTrue(r["capture_validated"])
        self.assertIsNotNone(r["plan"])
        self.assertEqual(r["model_execution"],"not-run")
        self.assertFalse(r["registration_executed"])
        self.assertFalse(r["published"])
        self.assertNotIn("Example",json.dumps(r))

    def test_other_script_hosts(self):
        for host in ('claude-code-local','workbuddy-local','chatgpt-work'):
            with self.subTest(host=host):
                self.args['host']=host
                self.out = Path(self.tmp.name)/host
                self.args['out']=self.out
                self.assertEqual(self.run_fake()['status'],'partial')

    def test_blocked_capture(self):
        r=self.run_fake("blocked")
        self.assertEqual(r["status"],"blocked")
        self.assertTrue(r["capture_validated"])
        self.assertIsNone(r["plan"])

    def test_tampered_capture(self):
        r=self.run_fake("tamper")
        self.assertEqual(r["status"],"execution-failed")
        self.assertFalse(r["capture_validated"])

    def test_timeout(self):
        r=self.run_fake("timeout")
        self.assertEqual(r["status"],"execution-failed")
        self.assertFalse(r["capture_validated"])

    def test_no_process_without_scope_or_host(self):
        for change in ({"host":"chatgpt"},{"allow_draft":False},{"authorize_network":False},
                       {"confirm_public_scope":False},{"confirm_egress_review":False},{"confirm_knowledge_non_sensitive":False},{"confirm_native_capabilities":False},
                       {"url":"https://example.com/s/a"},{"url":URL+"?x=1"},
                       {"out":native.ROOT/"no-native-output"}):
            with self.subTest(change=change):
                r=native.invoke(**{**self.args,**change},runner=lambda *a,**kw:self.fail("process called"))
                self.assertEqual(r["status"],"blocked")
                self.assertFalse(r["invocation_attempted"])
        self.assertFalse(self.out.exists())

    def test_candidate_explicit_selection_no_retry(self):
        script = Path(self.tmp.name) / "reader.py"
        script.write_text("# synthetic fixture, never executed")
        calls = []
        def runner(argv, **kwargs):
            calls.append(argv)
            self.assertEqual(argv[:3], [sys.executable, "-I", str(native.ROOT/native.CANDIDATE)])
            self.assertEqual(argv[3:7], ["--upstream-script", str(script), "--confirm-implementation-review", URL])
            return SimpleNamespace(returncode=2)
        args = {**self.args, "implementation":"upstream-tool-candidate", "upstream_script":script}
        denied = native.invoke(**args,runner=runner)
        self.assertFalse(denied["invocation_attempted"])
        self.assertEqual(calls,[])
        result = native.invoke(**args,confirm_implementation_review=True,runner=runner)
        self.assertEqual(result["implementation"],"upstream-tool-candidate")
        self.assertEqual(result["status"],"execution-failed")
        self.assertEqual(len(calls),1)

    def test_cli_offline_denial(self):
        r=subprocess.run([sys.executable,str(HERE/"native_intake.py"),URL,"--source-id","TEST-01",
                          "--out",str(self.out),"--host","codex-local"],capture_output=True,text=True,timeout=10)
        self.assertEqual(r.returncode,2)
        self.assertFalse(json.loads(r.stdout)["invocation_attempted"])
        self.assertFalse(self.out.exists())
