"""Offline candidate checks; no requests or external executable installation."""
import hashlib
import importlib.util
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

HERE = Path(__file__).resolve().parents[1] / "knowledge_value_chain"
spec = importlib.util.spec_from_file_location("adopt_candidate_test", HERE / "wechat_adopt_tool.py")
candidate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(candidate)

# Synthetic stand-in, never represented as the upstream implementation.
FIXTURE = b'''VERSION = "1.0.1"
from html.parser import HTMLParser
def looks_like_verification(value):
    return False
class ArticleParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_content = False
        self.found_content = False
    def handle_starttag(self, tag, attrs):
        if dict(attrs).get("id") == "js_content":
            self.in_content = self.found_content = True
        elif self.in_content:
            self.writer.start(tag, attrs)
    def handle_data(self, value):
        if self.in_content:
            self.writer.data(value)
    def handle_endtag(self, tag):
        if tag == "div":
            self.in_content = False
        elif self.in_content:
            self.writer.end(tag)
if __name__ == "__main__":
    raise AssertionError("upstream CLI must never execute")
'''
URL = "https://mp.weixin.qq.com/s/SYNTHETIC-01"

class AdoptCandidateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "reader.py"
        self.path.write_bytes(FIXTURE)

    def synthetic_reader(self):
        blob = hashlib.sha1(b"blob " + str(len(FIXTURE)).encode() + bytes([0]) + FIXTURE).hexdigest()
        with patch.object(candidate, "UPSTREAM_BLOB", blob), patch.object(candidate, "UPSTREAM_SHA256", hashlib.sha256(FIXTURE).hexdigest()):
            return candidate.pinned_reader(self.path)

    def test_pin_rejects_changed_dependency_before_execution(self):
        self.path.write_text("raise AssertionError('must not execute')")
        with self.assertRaises(candidate.intake.IntakeError):
            candidate.pinned_reader(self.path)

    def test_candidate_parity_and_hidden_content_mismatch(self):
        parse = candidate.extractor(self.synthetic_reader())
        self.assertEqual(parse("text/html", b'<div id="js_content"><p>Example</p></div>'), "Example")
        with self.assertRaises(candidate.intake.IntakeError):
            parse("text/html", b'<div id="js_content"><p>Example</p><span hidden>hidden</span></div>')

    def test_candidate_scope_and_redirect_stop(self):
        calls = []
        def transport(host,path):
            calls.append((host,path))
            raise candidate.intake.HTTPStatusError(302,"/verify_wx?secret=x",host)
        def parser(*_):
            self.fail("parser must not run after redirect")
        intake = candidate.intake
        rec, text = intake.collect("TEST-01", URL, allowed_hosts={"mp.weixin.qq.com"},
            network_authorized=True, public_scope_confirmed=True, enable_wechat=True,
            transport=transport, wechat_parser=parser)
        self.assertEqual(len(calls),1)
        self.assertEqual(rec["status"],"blocked")
        self.assertIsNone(text)
        self.assertNotIn("secret",rec["reason"])
        with self.assertRaises(intake.IntakeError):
            intake.collect("TEST-01","https://example.com/",allowed_hosts={"example.com"},
                network_authorized=True,public_scope_confirmed=True,enable_wechat=True,
                transport=transport,wechat_parser=parser)
        self.assertEqual(len(calls),1)

    def test_real_candidate_process_rejects_unpinned_script(self):
        out = Path(self.tmp.name)/"capture"
        args = [sys.executable,"-I",str(HERE/"wechat_adopt_tool.py"),
                "--upstream-script",str(self.path),"--confirm-implementation-review",URL,
                "--source-id","TEST-01","--allow-host","mp.weixin.qq.com",
                "--authorize-network","--confirm-public-scope","--enable-wechat-article",
                "--out",str(out)]
        r = subprocess.run(args,capture_output=True,text=True,timeout=10)
        self.assertEqual(r.returncode,2)
        self.assertIn("pinned upstream dependency",r.stderr)
        self.assertFalse(out.exists())
