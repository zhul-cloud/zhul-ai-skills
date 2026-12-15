import json
import os
import sys
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import install as lib

class UniversalInstallerTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.entries = lib.catalog(ROOT)

    def test_catalog_covers_registry_and_apps_with_practice_variant(self):
        rows = json.loads((ROOT / "registry/skills.json").read_text(encoding="utf-8"))["skills"]
        apps = {"zhul-sales-assistant", "zhul-knowledge-assistant",
                "zhul-content-assistant", "zhul-customer-due-diligence", "zhul-sales-assistant-practice"}
        self.assertEqual(set(self.entries), {r["name"] for r in rows} | apps)
        for row in rows:
            files = self.entries[row["name"]]
            self.assertEqual(files["references/source.md"], (ROOT / row["path"]).read_bytes())

        for files in self.entries.values():
            entry = files["SKILL.md"].decode()
            self.assertNotIn("Draft", entry)
            for rule in ("主动搜索", "用户要求离线", "宿主", "私有链接", "不得发送", "来源链接"):
                self.assertIn(rule, entry)
            self.assertTrue(all(k == "SKILL.md" or k.startswith("references/") for k in files))

    def test_sales_reuses_frozen_assets_and_hcqc(self):
        practice = self.entries["zhul-sales-assistant-practice"]
        offline = self.entries["zhul-sales-assistant"]
        for name in ("customer-message-analysis.md", "business-english-reply.md"):
            self.assertEqual(practice["references/" + name], offline["references/" + name])
        for files in (practice, offline):
            self.assertIn(b"human-communication-standard.md", files["SKILL.md"])
            self.assertIn("references/human-communication-standard.md", files)
        self.assertEqual(offline["references/mvp-instructions.md"],
                         (ROOT / "applications/sales-assistant/mvp-instructions.md").read_bytes())

    def test_cli_requires_install_confirmation_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            args = ["install.py", "install", "--host", "codex", "--scope", "project",
                    "--project", tmp, "--select", "zhul-sales-assistant"]
            with patch.object(sys, "argv", args):
                self.assertEqual(lib.main(), 2)
            with patch.object(sys, "argv", args + ["--confirm"]):
                self.assertEqual(lib.main(), 0)

    def test_complete_native_install_both_hosts(self):
        for host in lib.NATIVE:
            with self.subTest(host=host), tempfile.TemporaryDirectory(prefix="zhul user ") as tmp:
                base = Path(tmp)
                dest = lib.location(host, "user", home=base)
                lib.install(dest, self.entries)
                lib.verify(dest, self.entries)
                lib.install(dest, self.entries)
                self.assertEqual(set(lib.inventory(dest, self.entries).values()), {"current"})
                self.assertEqual(len(list(dest.iterdir())), len(self.entries))

    def test_conflict_aborts_before_first_install(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = lib.location("codex", "project", project=Path(tmp))
            conflict = dest / "zhul-sales-assistant"
            conflict.mkdir(parents=True)
            (conflict / "SKILL.md").write_text("user-owned", encoding="utf-8")
            with self.assertRaises((ValueError, OSError)):
                lib.install(dest, self.entries)
            self.assertEqual(list(dest.iterdir()), [conflict])
            self.assertEqual((conflict / "SKILL.md").read_text(encoding="utf-8"), "user-owned")

    def test_skip_foreign_conflicts_preserves_links_and_installs_other_entries(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            dest = lib.location("codex", "user", home=base)
            dest.mkdir(parents=True)
            external = base / "external"
            external.mkdir()
            marker = external / "SKILL.md"
            marker.write_bytes(b"existing")
            link = dest / "socratic-questioning"
            try:
                link.symlink_to(external, target_is_directory=True)
            except OSError as exc:
                if os.name == "nt" and getattr(exc, "winerror", None) == 1314:
                    self.skipTest("Windows symlink permission unavailable")
                raise
            foreign = dest / "first-principles"
            foreign.mkdir()
            (foreign / "SKILL.md").write_bytes(b"other")
            unrelated = dest / "unrelated"
            unrelated.symlink_to(external, target_is_directory=True)
            with self.assertRaisesRegex(ValueError, "socratic-questioning"):
                lib.filter_conflicts(dest, self.entries)
            usable, skipped = lib.filter_conflicts(dest, self.entries, True)
            self.assertEqual(set(skipped), {"socratic-questioning", "first-principles"})
            lib.install(dest, usable)
            lib.verify(dest, usable)
            self.assertEqual(len(usable), len(self.entries)-2)
            self.assertTrue(link.is_symlink())
            self.assertTrue(unrelated.is_symlink())
            self.assertEqual(marker.read_bytes(), b"existing")
            self.assertEqual((foreign / "SKILL.md").read_bytes(), b"other")
            self.assertTrue((dest / "zhul-sales-assistant/SKILL.md").is_file())

    def test_skip_does_not_hide_tampered_managed_entry(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = lib.location("codex", "user", home=Path(tmp))
            entry = lib.selected(self.entries, ["zhul-sales-assistant"])
            lib.install(dest, entry)
            (dest / "zhul-sales-assistant/SKILL.md").write_bytes(b"modified")
            usable, skipped = lib.filter_conflicts(dest, entry, True)
            self.assertEqual(skipped, {})
            with self.assertRaises(ValueError):
                lib.install(dest, usable)
            with self.assertRaises(ValueError):
                lib.verify(dest, usable)

    def test_replace_existing_link_and_foreign_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            dest = lib.location("codex", "user", home=base)
            dest.mkdir(parents=True)
            outside = base / "external"
            outside.mkdir()
            (outside / "SKILL.md").write_bytes(b"original")
            link = dest / "socratic-questioning"
            try:
                link.symlink_to(outside, target_is_directory=True)
            except OSError as exc:
                if os.name == "nt" and getattr(exc, "winerror", None) == 1314:
                    self.skipTest("Windows symlink permission unavailable")
                raise
            foreign = dest / "first-principles"
            foreign.mkdir()
            (foreign / "SKILL.md").write_bytes(b"foreign")
            unrelated = dest / "unrelated"
            unrelated.mkdir()
            (unrelated / "SKILL.md").write_bytes(b"keep")
            result = lib.replace_conflicts(dest, self.entries)
            backup = Path(result["archive"])
            self.assertEqual(set(result["replaced"]), {"socratic-questioning", "first-principles"})
            self.assertTrue((backup / "socratic-questioning").is_symlink())
            self.assertEqual((outside / "SKILL.md").read_bytes(), b"original")
            self.assertEqual((backup / "first-principles/SKILL.md").read_bytes(), b"foreign")
            self.assertEqual((unrelated / "SKILL.md").read_bytes(), b"keep")
            self.assertFalse(link.is_symlink())
            lib.verify(dest, self.entries)
            self.assertEqual(lib.replace_conflicts(dest, self.entries)["replaced"], [])

    def test_replace_regular_conflict_and_old_managed_version(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = lib.location("claude-code", "project", project=Path(tmp))
            lib.install(dest, {"one": {"SKILL.md": b"old"}})
            (dest / "two").write_bytes(b"foreign file")
            new = {"one": {"SKILL.md": b"new"}, "two": {"SKILL.md": b"new"}}
            result = lib.replace_conflicts(dest, new)
            archive = Path(result["archive"])
            self.assertEqual((archive / "one/SKILL.md").read_bytes(), b"old")
            self.assertEqual((archive / "two").read_bytes(), b"foreign file")
            lib.verify(dest, new)
            (dest / "one/SKILL.md").write_bytes(b"edited")
            with self.assertRaises(ValueError):
                lib.replace_conflicts(dest, new)
            self.assertEqual((dest / "one/SKILL.md").read_bytes(), b"edited")

    def test_interrupted_stage_and_retry(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = lib.location("codex", "user", home=Path(tmp))
            entries = {"one": {"SKILL.md": b"one"}, "two": {"SKILL.md": b"two"}}
            original = lib.write_entry
            def interrupted(path, name, files):
                if name == "two":
                    path.mkdir()
                    (path / "SKILL.md").write_bytes(b"partial")
                    raise KeyboardInterrupt()
                original(path, name, files)
            with patch.object(lib, "write_entry", side_effect=interrupted):
                with self.assertRaises(KeyboardInterrupt):
                    lib.install(dest, entries)
            self.assertTrue((dest / "one/SKILL.md").is_file())
            self.assertFalse((dest / "two").exists())
            first = (dest / "one/SKILL.md").stat().st_mtime_ns
            lib.install(dest, entries)
            lib.verify(dest, entries)
            self.assertEqual((dest / "one/SKILL.md").stat().st_mtime_ns, first)

    def test_interrupted_replacement_retry_preserves_backup(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = lib.location("codex", "user", home=Path(tmp))
            lib.install(dest, {"one": {"SKILL.md": b"old"}})
            entries = {"one": {"SKILL.md": b"new"}, "two": {"SKILL.md": b"new"}}
            original = lib.os.rename
            def interrupt_after_move(src, dst):
                original(src, dst)
                if Path(src) == dest / "one":
                    raise KeyboardInterrupt()
            with patch.object(lib.os, "rename", side_effect=interrupt_after_move):
                with self.assertRaises(KeyboardInterrupt):
                    lib.replace_conflicts(dest, entries)
            self.assertFalse((dest / "one").exists())
            lib.replace_conflicts(dest, entries)
            lib.verify(dest, entries)
            backups = list((dest.parent / ".zhul-library-backups").glob("replace-*/one/SKILL.md"))
            self.assertEqual([p.read_bytes() for p in backups], [b"old"])

    def test_legacy_incomplete_and_corrupt_receipt_repair(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = lib.location("codex", "user", home=Path(tmp))
            dest.mkdir(parents=True)
            (dest / "one").mkdir()
            (dest / "one/SKILL.md").write_bytes(b"partial")
            (dest / "two").mkdir()
            (dest / "two/SKILL.md").write_bytes(b"partial")
            (dest / "two" / lib.RECEIPT).write_bytes(b"{")
            entries = {"one": {"SKILL.md": b"complete"}, "two": {"SKILL.md": b"complete"}}
            with self.assertRaises(ValueError):
                lib.replace_conflicts(dest, entries)
            result = lib.replace_conflicts(dest, entries, repair=True)
            lib.verify(dest, entries)
            backup = Path(result["archive"])
            self.assertEqual((backup / "one/SKILL.md").read_bytes(), b"partial")
            self.assertEqual((backup / "two" / lib.RECEIPT).read_bytes(), b"{")

    def test_update_and_archival_uninstall(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = lib.location("claude-code", "project", project=Path(tmp))
            entries = {"one":{"SKILL.md":b"old"}}
            lib.install(dest, entries)
            new = {"one":{"SKILL.md":b"new"}, "two":{"SKILL.md":b"added"}}
            archive = Path(lib.replace_or_remove(dest, new))
            self.assertEqual((archive / "one/SKILL.md").read_bytes(), b"old")
            lib.verify(dest, new)
            retired = Path(lib.replace_or_remove(dest, new, remove=True))
            self.assertFalse((dest / "one").exists())
            self.assertFalse((dest / "two").exists())
            self.assertEqual((retired / "one/SKILL.md").read_bytes(), b"new")

    def test_tamper_stops_update_and_uninstall(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = lib.location("codex", "user", home=Path(tmp))
            entries = lib.selected(self.entries, ["zhul-sales-assistant"])
            lib.install(dest, entries)
            path = dest / "zhul-sales-assistant/SKILL.md"
            path.write_bytes(b"locally edited")
            for remove in (False, True):
                with self.assertRaises(ValueError):
                    lib.replace_or_remove(dest, entries, remove=remove)
            self.assertEqual(path.read_bytes(), b"locally edited")

    def test_upload_all_entries(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "packages"
            lib.export(out, self.entries)
            manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(set(manifest), set(self.entries))
            for name, files in self.entries.items():
                path = out / (name + ".zip")
                self.assertEqual(lib.sha(path.read_bytes()), manifest[name])
                with ZipFile(path) as z:
                    self.assertEqual(set(z.namelist()), {name + "/" + p for p in files})

if __name__ == "__main__":
    unittest.main()
