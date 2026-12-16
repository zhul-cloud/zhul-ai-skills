import hashlib
from pathlib import Path
import tempfile
import unittest

from scripts.verify_fouwell_sop_sources import verify_sources


class FouwellSourceCheckTests(unittest.TestCase):
    def test_identity_missing_mismatch(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "a.xlsx").write_bytes(b"synthetic")
            sha = hashlib.sha256(b"synthetic").hexdigest()
            items = [{"id": "a", "filename": "a.xlsx", "expected_sha256": sha},
                     {"id": "b", "filename": "a.xlsx", "expected_sha256": "0"*64},
                     {"id": "c", "filename": "c.xlsx", "expected_sha256": sha}]
            result = verify_sources(root, items)
            self.assertEqual([r["status"] for r in result], ["matched", "mismatch", "missing"])
            self.assertEqual(result[0]["observed_sha256"], sha)
            self.assertIsNone(result[2]["observed_sha256"])

    def test_path_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaises(ValueError):
                verify_sources(folder, [{"id": "a", "filename": "../a.xlsx",
                                        "expected_sha256": "0"*64}])


if __name__ == "__main__":
    unittest.main()
