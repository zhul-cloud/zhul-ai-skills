"""Offline host route policy tests; no host, browser, network or model calls."""
import importlib.util
from pathlib import Path
import unittest

path=Path(__file__).resolve().parents[1]/"knowledge_value_chain"/"host_capabilities.py"
spec=importlib.util.spec_from_file_location("capability_policy",path)
policy=importlib.util.module_from_spec(spec)
spec.loader.exec_module(policy)

class HostCapabilityTests(unittest.TestCase):
    def setUp(self):
        self.base=dict(allow_draft=True,public_scope=True,non_sensitive=True,
                       source_permission="confirmed",egress="confirmed")
        self.script=dict(shell="confirmed",python="confirmed",checkout="confirmed",network="confirmed")
    def choose(self,host,**kw):
        return policy.route(**{**self.base,"host":host,**kw})
    def test_script_hosts(self):
        for host in policy.SCRIPT_HOSTS:
            with self.subTest(host=host):
                self.assertEqual(self.choose(host,**self.script)["route"],"script")
    def test_browser_hosts_and_priority(self):
        for host in policy.POLICY:
            self.assertEqual(self.choose(host,browser="confirmed")["route"],"browser")
        self.assertEqual(self.choose("chatgpt-work",browser="confirmed",**self.script)["route"],"browser")
        for host in ("codex-local","codex-cloud","claude-code-local","workbuddy-local"):
            self.assertEqual(self.choose(host,browser="confirmed",**self.script)["route"],"script")
        self.assertEqual(self.choose("chatgpt-chat",**self.script)["route"],"stop")
    def test_unknown_and_missing_capabilities(self):
        for host in policy.POLICY:
            self.assertEqual(self.choose(host)["status"],"needs-input")
        self.assertEqual(self.choose("fake",**self.script)["status"],"blocked")
        for name in self.script:
            self.assertEqual(self.choose("codex-cloud",**{**self.script,name:"unknown"})["route"],"stop")
    def test_denial_never_switches(self):
        for field in ("browser","shell","python","checkout","network","egress","source_permission"):
            self.assertEqual(self.choose("workbuddy-local",**{**self.script,"browser":"confirmed",field:"denied"})["route"],"stop")
    def test_scope_and_prior_attempt(self):
        for k in ("allow_draft","public_scope","non_sensitive"):
            self.assertEqual(self.choose("chatgpt-work",browser="confirmed",**{k:False})["route"],"stop")
        for previous in ("failed","blocked","partial"):
            self.assertEqual(self.choose("chatgpt-work",browser="confirmed",previous=previous)["route"],"stop")
    def test_supplied_text_distinct(self):
        r=self.choose("chatgpt-chat",supplied_text=True,public_scope=False)
        self.assertEqual(r["route"],"provided-text")
        self.assertEqual(r["execution"],"not-run")
        self.assertFalse(r["authorization_verified"])
        self.assertEqual(self.choose("chatgpt-chat",supplied_text=True,source_permission="denied")["route"],"stop")
