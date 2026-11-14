import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"workbuddy"))
import package as p

class WorkBuddyTests(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory();self.addCleanup(t.cleanup);self.root=Path(t.name)
        self.bundle=self.root/"bundle"
        p.u.export("workbuddy","客户背调",self.bundle,True)
        self.out=self.root/"skill.zip"
    def test_zip(self):
        result=p.pack(self.bundle,self.out,True)
        self.assertEqual(result["installation"],"not-run")
        self.assertTrue(p.verify(self.bundle,self.out))
        with zipfile.ZipFile(self.out) as z:
            self.assertIn(p.u.SKILL+"/SKILL.md",z.namelist())
            self.assertNotIn("manifest.json",z.namelist())
    def test_draft(self):
        with self.assertRaises(ValueError):p.pack(self.bundle,self.out)
        self.assertFalse(self.out.exists())
    def test_no_overwrite(self):
        p.pack(self.bundle,self.out,True)
        with self.assertRaises(FileExistsError):p.pack(self.bundle,self.out,True)
    def test_tampered_zip(self):
        p.pack(self.bundle,self.out,True)
        with zipfile.ZipFile(self.out,"a") as z:z.writestr("../unexpected.txt","bad")
        with self.assertRaises(ValueError):p.verify(self.bundle,self.out)
    def test_wrong_host(self):
        b=self.root/"codex";p.u.export("codex","客户背调",b,True)
        with self.assertRaises(ValueError):p.pack(b,self.out,True)
    def test_modified_bundle(self):
        (self.bundle/"skills"/p.u.SKILL/"SKILL.md").write_text("bad")
        with self.assertRaises(ValueError):p.pack(self.bundle,self.out,True)
