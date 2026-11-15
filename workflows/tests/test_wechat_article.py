"""Synthetic K04.6 regression. No network or third-party article."""
import importlib.util
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parents[1] / "knowledge_value_chain"
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

intake = load("wechat_intake_test", HERE / "online_intake.py")
bridge = load("wechat_bridge_test", HERE / "bridge.py")
URL = "https://mp.weixin.qq.com/s/SYNTHETIC-01"
HTML = '<html><title>Example</title><div>Navigation</div><div id="js_content"><p>第一段 &amp; 正文</p><script>alert(1)</script><p>第二段<img src="https://example.com/x"></p><span hidden>Hidden</span></div><footer>Footer</footer></html>'.encode()

class WeChatAdapterTest(unittest.TestCase):
    def capture(self, data=HTML, url=URL, enabled=True, media="text/html"):
        calls = []
        def transport(host, path):
            calls.append((host, path))
            return media, data
        record, text = intake.collect("TEST-01", url, allowed_hosts={intake.urlsplit(url).hostname},
            network_authorized=True, public_scope_confirmed=True,
            transport=transport, enable_wechat=enabled)
        return record, text, calls

    def test_text_and_hashes(self):
        rec, text, calls = self.capture()
        self.assertEqual(calls, [("mp.weixin.qq.com", "/s/SYNTHETIC-01")])
        self.assertEqual(text, "第一段 & 正文\n第二段")
        self.assertEqual(rec["status"], "partial")
        self.assertEqual(rec["source_sha256"], intake.sha(HTML))
        self.assertEqual(rec["text_sha256"], intake.sha(text.encode()))
        self.assertEqual(rec["coverage"], intake.WECHAT_COVERAGE)
        self.assertIsNone(rec["title"])
        self.assertFalse(rec["derive_authorized"])
        self.assertFalse(rec["commercial_draft_authorized"])
        self.assertFalse(rec["publication_draft_authorized"])
        bridge.validate_record(rec)

    def test_default_and_unsupported_routes_never_fetch(self):
        for url, flag in [(URL, False), ("https://other.weixin.qq.com/s/abc", True),
                          ("https://mp.weixin.qq.com/other", True), ("https://www.xiaohongshu.com/s/a", True),
                          ("https://www.douyin.com/s/a", True)]:
            with self.subTest(url=url, flag=flag):
                rec, text, calls = self.capture(url=url, enabled=flag)
                self.assertEqual(rec["status"], "blocked")
                self.assertIsNone(text)
                self.assertEqual(calls, [])

    def test_gate_before_transport(self):
        def fail(*args):
            self.fail("network called without permission")
        with self.assertRaises(intake.IntakeError):
            intake.collect("TEST-01", URL, allowed_hosts={"mp.weixin.qq.com"},
                           public_scope_confirmed=True, enable_wechat=True, transport=fail)
        with self.assertRaises(intake.IntakeError):
            intake.collect("TEST-01", URL, allowed_hosts=set(), network_authorized=True,
                           public_scope_confirmed=True, enable_wechat=True, transport=fail)
        with self.assertRaises(intake.IntakeError):
            self.capture(url=URL+"?token=x")

    def test_blocked_contents(self):
        for data in [
            b"<html><title>captcha</title><div id='js_content'>stub</div></html>",
            b"<html><div>Not an article</div></html>",
            b"<template><div id='js_content'>fake</div></template>",
            b"<div id='js_content'><p>unclosed</div>",
            b"<div id='js_content'>A</div><div id='js_content'>B</div>",
            b"<div id='js_content'><img src='x'></div>",
            b"\xff",
            b"x"*(intake.MAX_BYTES+1),
        ]:
            with self.subTest(data=data[:50]):
                rec, text, calls = self.capture(data)
                self.assertEqual(rec["status"], "blocked")
                self.assertIsNone(text)
                self.assertIsNone(rec["source_sha256"])
                self.assertEqual(len(calls), 1)
                bridge.validate_record(rec)

    def test_non_html(self):
        self.assertEqual(self.capture(media="text/plain")[0]["status"], "blocked")

    def test_safe_failure_diagnostics(self):
        examples = [
            (b"<title>captcha</title>", "wechat-access-page"),
            (b"<html>No container</html>", "wechat-container"),
            (b"<div id='js_content'><img src='x'></div>", "wechat-empty"),
            (b"\xff", "text-decoding"),
        ]
        for data, code in examples:
            with self.subTest(code=code):
                rec, text, calls = self.capture(data)
                self.assertTrue(rec["reason"].endswith(code))
                self.assertEqual(len(calls), 1)
                self.assertIsNone(text)
                bridge.validate_record(rec)
        for message in ("secret URL https://example.com/private", "cookie=private"):
            self.assertNotIn(message, intake.block_reason(intake.IntakeError(message)))
            self.assertNotIn(message, intake.block_reason(OSError(message)))
        self.assertTrue(intake.block_reason(intake.IntakeError(
            "non-200 response; no redirect or authentication retry")).endswith("http-non-200"))

    def test_adapted_reader_parity_and_observed_metadata(self):
        reader = load("adapted_reader_test", HERE / "wechat_reader.py")
        data = b'<html><head><meta property="og:title" content="Example"><meta name="author" content="Synthetic"></head><body><div id="js_content"><h2>Heading</h2><p>Body &amp; details <a href="https://example.test/private">link</a></p><img src="https://example.test/image"></div></body></html>'
        item = reader.parse_article(data.decode())
        self.assertEqual(item["title"], "Example")
        self.assertEqual(item["author"], "Synthetic")
        self.assertIsNone(item["image_count"])
        self.assertEqual(item["body"], "Heading\nBody & details link")
        self.assertEqual(intake.parse_wechat("text/html", data), intake.parse_wechat_baseline("text/html", data))
        record, body, calls = self.capture(data)
        self.assertEqual(body, item["body"])
        self.assertEqual(len(calls), 1)
        self.assertIsNone(record["title"])
        self.assertIsNone(record["author"])
        self.assertEqual(record["license"], "unknown")
        self.assertNotIn("example.test", body)
        bridge.validate_record(record)

    def test_adapted_reader_conservative_visibility_and_verification(self):
        safe = b'<div id="js_content"><p>Visible</p><section aria-hidden="true">secret</section><span style="display:none">secret</span><template>secret</template></div>'
        self.assertEqual(self.capture(safe)[1], "Visible")
        for data in (b'<div hidden><div id="js_content">hidden</div></div>',
                     b'<div id="js_content" style="visibility:hidden">hidden</div>',
                     b'<template><div id="js_content">fake</div></template><div id="js_content">actual</div>',
                     '<title>安全验证</title><div id="js_content">stub</div>'.encode()):
            with self.subTest(data=data):
                record, body, calls = self.capture(data)
                self.assertEqual(record["status"], "blocked")
                self.assertEqual(len(calls), 1)
                self.assertIsNone(body)

    def test_access_check_never_reaches_adapted_reader(self):
        calls = []
        def redirect(host, path):
            calls.append((host,path))
            raise intake.HTTPStatusError(302, "/verify_wx?private=secret", host)
        original = intake.parse_wechat
        try:
            intake.parse_wechat = lambda *_: self.fail("reader invoked after access check")
            rec, body = intake.collect("TEST-01", URL, allowed_hosts={"mp.weixin.qq.com"},
                network_authorized=True, public_scope_confirmed=True, enable_wechat=True,
                transport=redirect)
        finally:
            intake.parse_wechat=original
        self.assertEqual(len(calls),1)
        self.assertEqual(rec["status"],"blocked")
        self.assertIsNone(body)
        self.assertEqual(rec["reason"],"transport or extraction blocked: http-status-302; redirect-access-check")
        self.assertNotIn("secret",rec["reason"])

    def test_bridge_learn_and_tamper(self):
        rec, text, _ = self.capture()
        req = {"app":"knowledge-assistant","allow_draft":True,"intent":"learn",
               "task_id":"TEST-01","cohort":"synthetic","category":"knowledge",
               "record_sha256":bridge.canonical_digest(rec),"text_sha256":rec["text_sha256"],
               "read_authorized":True,"derive_authorized":False,
               "value":"unknown","comparison":"unknown","identity":None,"editorial":None}
        result = bridge.bridge(rec, text.encode(), req)
        self.assertEqual(result["source"]["adapter"], "wechat")
        self.assertEqual(result["integrity"], "record-reference-and-text-matched")
        self.assertFalse(result["source_rights_verified"])
        self.assertFalse(result["registration_executed"])
        self.assertEqual(result["model_execution"], "not-run")
        with self.assertRaises(bridge.BridgeError):
            bridge.bridge(rec, b"changed", req)
        with self.assertRaises(bridge.BridgeError):
            bridge.validate_record({**rec, "coverage":"complete"})
        with self.assertRaises(bridge.BridgeError):
            bridge.validate_record({**rec, "locator":"https://other.weixin.qq.com/s/abc"})

if __name__ == "__main__":
    unittest.main()
