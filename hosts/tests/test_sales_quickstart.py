import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "hosts"))
import sales_quickstart as quick

class SalesQuickstartTest(unittest.TestCase):
    def test_native_install_and_verify(self):
        for host in quick.NATIVE:
            with self.subTest(host=host), tempfile.TemporaryDirectory(prefix="sales pilot ") as d:
                project = Path(d)
                report = quick.install(project, host, True, True, ROOT)
                self.assertEqual(report["host_validation"], "not-run")
                dest = project / quick.NATIVE[host] / quick.sales.NAME
                self.assertEqual(len(quick.manager.tree(dest)), 4)
                self.assertEqual(quick.verify(project, host, ROOT), report)
                with self.assertRaises(ValueError):
                    quick.install(project, host, True, True, ROOT)

    def test_consent_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            project = Path(d)
            for draft, confirm in [(False, True), (True, False)]:
                with self.assertRaises(ValueError):
                    quick.install(project, "codex", draft, confirm, ROOT)
            self.assertFalse((project / ".agents").exists())
            dest = project / ".agents/skills/zhul-sales-assistant"
            dest.mkdir(parents=True)
            original = dest / "SKILL.md"
            original.write_text("user-owned", encoding="utf-8")
            with self.assertRaises(ValueError):
                quick.install(project, "codex", True, True, ROOT)
            self.assertEqual(original.read_text(encoding="utf-8"), "user-owned")

    def test_tampered_install(self):
        with tempfile.TemporaryDirectory() as d:
            project = Path(d)
            quick.install(project, "codex", True, True, ROOT)
            dest = project / ".agents/skills/zhul-sales-assistant"
            (dest / "references/mvp-instructions.md").write_text("changed", encoding="utf-8")
            with self.assertRaises(ValueError):
                quick.verify(project, "codex", ROOT)

    def test_existing_non_directory(self):
        with tempfile.TemporaryDirectory() as d:
            project = Path(d)
            (project / ".agents").write_text("keep me", encoding="utf-8")
            with self.assertRaises((ValueError, OSError)):
                quick.install(project, "codex", True, True, ROOT)
            self.assertEqual((project / ".agents").read_text(encoding="utf-8"), "keep me")

if __name__ == "__main__":
    unittest.main()
