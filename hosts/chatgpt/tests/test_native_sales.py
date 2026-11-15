import importlib.util
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("native_sales", ROOT / "hosts/chatgpt/native_sales.py")
native = importlib.util.module_from_spec(spec)
spec.loader.exec_module(native)

class NativeSalesTest(unittest.TestCase):
    def test_pack_and_verify(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "sales.zip"
            native.pack(p, True, ROOT)
            self.assertTrue(native.verify(p, ROOT))
            with ZipFile(p) as z:
                self.assertEqual(len(z.namelist()), 4)
                self.assertEqual(sum(x.endswith("/SKILL.md") for x in z.namelist()), 1)
            with self.assertRaises(FileExistsError):
                native.pack(p, True, ROOT)

    def test_requires_draft_consent(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "sales.zip"
            with self.assertRaises(ValueError):
                native.pack(p, False, ROOT)
            self.assertFalse(p.exists())

    def test_extra_file_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "sales.zip"
            native.pack(p, True, ROOT)
            with ZipFile(p, "a") as z:
                z.writestr("extra.txt", "unexpected")
            with self.assertRaises(ValueError):
                native.verify(p, ROOT)

if __name__ == "__main__":
    unittest.main()
