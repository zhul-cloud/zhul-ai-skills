import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import manager as m

class DistributionTests(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory();self.addCleanup(t.cleanup);self.root=Path(t.name)
        self.project=self.root/"project";self.project.mkdir()
        self.bundle=self.root/"bundle"
        m.u.export("codex","客户背调",self.bundle,True)
    def install(self):
        return m.install(self.bundle,self.project,True,True)
    def next_bundle(self,version="0.1.0"):
        p=self.root/"next";manifest=m.u.export("codex","客户背调",p,True)
        manifest["application_version"]=version
        row=next(x for x in manifest["files"] if x["file"].endswith("/SKILL.md"))
        target=p/row["file"];target.write_bytes(target.read_bytes()+b"\n# Synthetic test revision\n")
        row["sha256"]=hashlib.sha256(target.read_bytes()).hexdigest()
        (p/"manifest.json").write_text(json.dumps(manifest),encoding="utf-8")
        return p
    def test_install_status(self):
        self.assertEqual(m.status(self.project,"codex")["status"],"not-installed")
        result=self.install()
        self.assertEqual(result["status"],"files-verified")
        self.assertEqual(result["host_validation"],"not-run")
        self.assertEqual(result,m.status(self.project,"codex"))
    def test_claude(self):
        p=self.root/"claude";m.u.export("claude-code","客户背调",p,True)
        result=m.install(p,self.project,True,True)
        self.assertEqual(result["host"],"claude-code")
        self.assertTrue((self.project/".claude/skills"/m.u.SKILL/"SKILL.md").is_file())
    def test_confirmation(self):
        with self.assertRaises(ValueError):m.install(self.bundle,self.project,False,True)
        self.assertFalse((self.project/".agents").exists())
    def test_draft(self):
        with self.assertRaises(ValueError):m.install(self.bundle,self.project,True,False)
    def test_update_rollback(self):
        old=self.install();new=m.install(self.next_bundle(),self.project,True,True,True)
        self.assertNotEqual(old["bundle_id"],new["bundle_id"])
        self.assertEqual(m.rollback(self.project,"codex",old["bundle_id"],True,True),old)
        self.assertEqual(m.rollback(self.project,"codex",new["bundle_id"],True,True),new)
    def test_same_bundle(self):
        self.install()
        with self.assertRaises(ValueError):m.install(self.bundle,self.project,True,True,True)
    def test_unmanaged(self):
        _,dest=m.location(self.project,"codex");dest.mkdir(parents=True)
        file=dest/"SKILL.md";file.write_text("user owned")
        with self.assertRaises(ValueError):self.install()
        self.assertEqual(file.read_text(),"user owned")
    def test_modified(self):
        self.install();_,dest=m.location(self.project,"codex")
        (dest/"SKILL.md").write_text("changed")
        with self.assertRaises(ValueError):m.install(self.next_bundle(),self.project,True,True,True)
        self.assertEqual((dest/"SKILL.md").read_text(),"changed")
    def test_symlink(self):
        outside=self.root/"outside";outside.mkdir()
        (self.project/".agents").symlink_to(outside,target_is_directory=True)
        with self.assertRaises(ValueError):self.install()
        self.assertFalse(list(outside.iterdir()))
    def test_tampered_bundle(self):
        p=self.bundle/".agents/skills"/m.u.SKILL/"SKILL.md";p.write_text("changed")
        with self.assertRaises(ValueError):self.install()
    def test_chatgpt_manual(self):
        p=self.root/"chatgpt";m.u.export("chatgpt","客户背调",p,True)
        with self.assertRaises(ValueError):m.install(p,self.project,True,True)
    def test_downgrade(self):
        p=self.next_bundle("0.0.9");self.install()
        with self.assertRaises(ValueError):m.install(p,self.project,True,True,True)
    def test_rollback_gate(self):
        old=self.install();m.install(self.next_bundle(),self.project,True,True,True)
        with self.assertRaises(ValueError):m.rollback(self.project,"codex",old["bundle_id"],False,True)
        with self.assertRaises(ValueError):m.rollback(self.project,"codex",old["bundle_id"],True,False)
