import hashlib
import json
import os
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import manager as m

class DistributionTests(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory(prefix="zhul distribution ");self.addCleanup(t.cleanup);self.root=Path(t.name)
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
    def junction(self,link,target):
        # Both endpoints belong to this test. Remove the link itself before temp cleanup.
        self.assertTrue(link.absolute().is_relative_to(self.root))
        self.assertTrue(target.resolve().is_relative_to(self.root))
        self.assertFalse(link.exists());self.assertTrue(target.is_dir())
        result=subprocess.run(["cmd","/d","/c","mklink","/J",str(link),str(target)],capture_output=True)
        self.assertEqual(result.returncode,0,(result.stdout,result.stderr))
        def unlink():
            self.assertTrue(link.lstat().st_file_attributes&stat.FILE_ATTRIBUTE_REPARSE_POINT)
            link.rmdir()  # Junction only; never recurse into its target.
        self.addCleanup(unlink)
        self.assertFalse(link.is_symlink())
        self.assertTrue(link.is_dir())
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
        try:(self.project/".agents").symlink_to(outside,target_is_directory=True)
        except OSError as exc:
            if os.name=="nt" and exc.winerror==1314:self.skipTest("Windows symlink privilege unavailable; real junction cases run separately")
            raise
        with self.assertRaises(ValueError):self.install()
        self.assertFalse(list(outside.iterdir()))
    @unittest.skipIf(os.name=="nt","POSIX parent alias regression; Windows uses a real junction")
    def test_canonical_parent_alias(self):
        link=self.root/"parent-alias";link.symlink_to(self.root,target_is_directory=True)
        self.assertEqual(m.install(self.bundle,link/"project",True,True),m.status(self.project,"codex"))
    @unittest.skipUnless(os.name=="nt","Windows junction regression")
    def test_project_junction_and_canonical_parent(self):
        outside=self.root/"outside";outside.mkdir();(outside/"project").mkdir()
        link=self.root/"project-link";self.junction(link,outside)
        with self.assertRaises(ValueError):m.install(self.bundle,link,True,True)
        # An alias above the explicitly chosen real project is canonicalized;
        # it is not a link inside that project's deployment tree.
        result=m.install(self.bundle,link/"project",True,True)
        self.assertEqual(result,m.status(outside/"project","codex"))
    @unittest.skipUnless(os.name=="nt","Windows junction regression")
    def test_install_destination_junctions(self):
        for i,relative in enumerate((".agents",".agents/skills",".agents/skills/"+m.u.SKILL)):
            with self.subTest(relative=relative):
                project=self.root/("project-"+str(i));project.mkdir()
                outside=self.root/("outside-"+str(i));outside.mkdir()
                sentinel=outside/"sentinel.txt";sentinel.write_bytes(b"user-owned synthetic sentinel")
                link=project/relative;link.parent.mkdir(parents=True,exist_ok=True)
                self.junction(link,outside)
                with self.assertRaises(ValueError):m.install(self.bundle,project,True,True)
                self.assertEqual(list(outside.iterdir()),[sentinel])
                self.assertEqual(sentinel.read_bytes(),b"user-owned synthetic sentinel")
    @unittest.skipUnless(os.name=="nt","Windows junction regression")
    def test_archive_junction_blocks_update(self):
        old=self.install();outside=self.root/"outside";outside.mkdir()
        sentinel=outside/"sentinel.txt";sentinel.write_bytes(b"user-owned synthetic sentinel")
        self.junction(self.project/".zhul-distribution",outside)
        with self.assertRaises(ValueError):m.install(self.next_bundle(),self.project,True,True,True)
        self.assertEqual(m.status(self.project,"codex"),old)
        self.assertEqual(list(outside.iterdir()),[sentinel])
        self.assertEqual(sentinel.read_bytes(),b"user-owned synthetic sentinel")
    @unittest.skipUnless(os.name=="nt","Windows junction regression")
    def test_archive_snapshot_junction_blocks_rollback(self):
        old=self.install();new=m.install(self.next_bundle(),self.project,True,True,True)
        archive=m.history_dir(self.project,"codex")/old["bundle_id"]
        outside=self.root/"outside-snapshot";archive.rename(outside)
        before=m.tree(outside);self.junction(archive,outside)
        with self.assertRaises(ValueError):m.rollback(self.project,"codex",old["bundle_id"],True,True)
        self.assertEqual(m.status(self.project,"codex"),new)
        self.assertEqual(m.tree(outside),before)
    @unittest.skipUnless(os.name=="nt","Windows junction regression")
    def test_bundle_junctions(self):
        link=self.root/"bundle-link";self.junction(link,self.bundle)
        with self.assertRaises(ValueError):m.install(link,self.project,True,True)
        refs=self.bundle/".agents/skills"/m.u.SKILL/"references"
        outside=self.root/"outside-payload";refs.rename(outside)
        before=m.tree(outside);self.junction(refs,outside)
        with self.assertRaises(ValueError):self.install()
        self.assertEqual(m.tree(outside),before)
        self.assertFalse((self.project/".agents").exists())
    @unittest.skipUnless(os.name=="nt","Windows junction regression")
    def test_installed_payload_junction(self):
        self.install();_,dest=m.location(self.project,"codex")
        refs=dest/"references";outside=self.root/"outside-installed";refs.rename(outside)
        before=m.tree(outside);self.junction(refs,outside)
        with self.assertRaises(ValueError):m.status(self.project,"codex")
        with self.assertRaises(ValueError):m.install(self.next_bundle(),self.project,True,True,True)
        self.assertEqual(m.tree(outside),before)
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
