import hashlib
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import universal as u

class UniversalTests(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory();self.addCleanup(t.cleanup);self.root=Path(t.name)
    def export(self,host):
        p=self.root/host;m=u.export(host,"客户背调",p,True);return p,m
    def test_all_layouts(self):
        for host in u.TARGETS:
            p,m=self.export(host)
            self.assertTrue(u.verify(p))
            self.assertEqual(m["installation"],"not-run")
            self.assertEqual(m["host_validation"],"not-run")
            if host!="chatgpt":
                entry=p/u.TARGETS[host]/u.SKILL/"SKILL.md"
                self.assertTrue(entry.is_file())
                self.assertIn("name: "+u.SKILL,entry.read_text(encoding="utf-8"))
    def test_shared_assets(self):
        p,m=self.export("chatgpt")
        for host in ("claude-code","codex","workbuddy"):
            q,_=self.export(host)
            for name in (*u.ASSETS,"project-instructions.txt"):
                self.assertEqual((p/name).read_bytes(),(q/u.TARGETS[host]/u.SKILL/"references"/name).read_bytes())
    def test_draft_gate(self):
        with self.assertRaises(ValueError):u.export("codex","客户背调",self.root/"blocked")
        self.assertFalse((self.root/"blocked").exists())
    def test_unknown_host(self):
        with self.assertRaises(ValueError):u.export("unknown","客户背调",self.root/"blocked",True)
    def test_unknown_application(self):
        with self.assertRaises(ValueError):u.export("codex","客户解读",self.root/"blocked",True)
    def test_no_overwrite(self):
        p,_=self.export("codex")
        with self.assertRaises(FileExistsError):u.export("codex","客户背调",p,True)
    def test_tamper(self):
        p,m=self.export("claude-code")
        (p/m["files"][0]["file"]).write_text("changed")
        with self.assertRaises(ValueError):u.verify(p)
    def test_extra(self):
        p,_=self.export("chatgpt");(p/"unknown.py").touch()
        with self.assertRaises(ValueError):u.verify(p)
    def test_no_executable_payload(self):
        for host in u.TARGETS:
            p,m=self.export(host)
            self.assertFalse(any(Path(x["file"]).suffix not in {".md",".txt",".json"} for x in m["files"]))
