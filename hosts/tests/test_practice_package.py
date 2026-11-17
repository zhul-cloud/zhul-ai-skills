import json
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from hosts.codex.build_practice_v0_2_package import build


class PracticePackageTests(unittest.TestCase):
    def test_reproducible_complete_package(self):
        with tempfile.TemporaryDirectory() as tmp:
            a = Path(tmp) / "a.zip"
            b = Path(tmp) / "b.zip"
            first = build(a, ROOT)
            second = build(b, ROOT)
            self.assertEqual(first["sha256"], second["sha256"])
            with ZipFile(a) as archive:
                names = set(archive.namelist())
                self.assertIn("zhul-sales-assistant-practice-v0.2-draft/SKILL.md", names)
                self.assertIn("zhul-sales-assistant-practice-v0.2-draft/manifest.json", names)
                manifest = json.loads(archive.read("zhul-sales-assistant-practice-v0.2-draft/manifest.json"))
                self.assertEqual(manifest["source_commit"], first["source_commit"])
                self.assertTrue(manifest["auto_activate"] is False)
                for rel in manifest["files"]:
                    self.assertIn("zhul-sales-assistant-practice-v0.2-draft/" + rel, names)


if __name__ == "__main__":
    unittest.main()
