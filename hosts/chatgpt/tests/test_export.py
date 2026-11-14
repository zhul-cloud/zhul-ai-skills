import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from export import export,ASSETS,ROOT

class ExportTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.out=Path(self.tmp.name)/"bundle"
    def test_draft_gate(self):
        with self.assertRaises(ValueError):export("客户背调",self.out)
        self.assertFalse(self.out.exists())
    def test_export(self):
        m=export("客户背调",self.out,True)
        self.assertEqual(m["installation"],"not-run")
        self.assertEqual(m["host_validation"],"not-run")
        self.assertEqual(len(m["files"]),len(ASSETS)+1)
        for f in m["files"]:
            raw=(self.out/f["file"]).read_bytes()
            self.assertEqual(raw,(ROOT/f["source"]).read_bytes())
            self.assertEqual(hashlib.sha256(raw).hexdigest(),f["sha256"])
    def test_allowlist(self):
        m=export("客户背调",self.out,True)
        self.assertEqual(set(p.name for p in self.out.iterdir()),set(ASSETS)|{"project-instructions.txt","manifest.json"})
        self.assertFalse(any(p.suffix in {".py",".sh"} for p in self.out.iterdir()))
    def test_no_overwrite(self):
        self.out.mkdir()
        with self.assertRaises(FileExistsError):export("客户背调",self.out,True)
    def test_unknown(self):
        with self.assertRaises(ValueError):export("客户解读",self.out,True)
    def test_skill_provenance(self):
        m=export("客户背调",self.out,True)
        self.assertEqual({f["skill"] for f in m["files"] if "skill" in f},{"customer-research","customer-qualification"})
        self.assertEqual(json.loads((self.out/"manifest.json").read_text(encoding="utf-8")),m)
