import json
import os
import shutil
import sys
import subprocess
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
            self.assertIn(b"Draft consent", files["SKILL.md"])
        for name, files in self.entries.items():
            self.assertIn("SKILL.md", files)
            # Upload packages hold instructions and references only. The one exception is the
            # pinned site assets of an entry listed in ASSETS; every other entry stays text-only.
            extra = {"assets/" + rel for rel in lib.ASSETS.get(name, {})}
            self.assertTrue(all(k == "SKILL.md" or k.startswith("references/") or k in extra for k in files), name)
        self.assertEqual(sorted(lib.ASSETS), ["b2b-inquiry-site"])

    def test_codex_vnext_uses_one_canonical_name_and_preserves_backup(self):
        entries = lib.catalog(ROOT, include_codex_vnext=True)
        name = "zhul-sales-assistant"
        self.assertEqual(set(entries), set(self.entries))
        self.assertNotEqual(entries[name]["SKILL.md"], self.entries[name]["SKILL.md"])
        candidate = entries[name]
        registry = json.loads((ROOT / "registry/sales-assistant-beta.json").read_text(encoding="utf-8"))
        self.assertEqual(registry["lifecycle"], "beta")
        self.assertIn(b"v0.1.0", candidate["SKILL.md"])
        self.assertIn(b"Draft", lib.codex_vnext_draft_entry(ROOT)[1]["SKILL.md"])
        self.assertNotIn(b"Draft", candidate["SKILL.md"])
        self.assertNotIn(b"Draft", candidate["references/vnext-instructions.md"])
        self.assertIn(b"synthetic only", candidate["SKILL.md"])
        self.assertIn(b"Evidence-Based Value Selling", candidate["references/vnext-instructions.md"])
        self.assertIn(b"Relationship", candidate["references/vnext-instructions.md"])
        for path in ("references/customer-message-analysis.md",
                     "references/sales-conversation.md",
                     "references/sales-conversation-conversation-model.md",
                     "references/sales-discovery.md",
                     "references/sales-follow-up.md",
                     "references/business-english-reply.md",
                     "references/hcqc.md"):
            self.assertTrue(candidate[path], path)
        self.assertEqual(
            candidate["references/sales-conversation.md"],
            (ROOT / "skills/domain/sales-conversation/SKILL.md").read_bytes()
        )
        with tempfile.TemporaryDirectory() as tmp:
            dest = lib.location("codex", "user", home=Path(tmp))
            # Current users have the frozen canonical name; do not overwrite
            # unless the managed source is verified and backup is captured.
            lib.install(dest, {name: self.entries[name]})
            previous = (dest / name / "SKILL.md").read_bytes()
            migration = lib.replace_conflicts(dest, {name: candidate})
            self.assertEqual(migration["replaced"], [name])
            self.assertEqual(
                (Path(migration["archive"]) / name / "SKILL.md").read_bytes(),
                previous,
            )
            lib.verify(dest, {name: candidate})
            self.assertEqual(lib.inventory(dest, {name: candidate})[name], "current")
            self.assertFalse((dest / "zhul-sales-assistant-vnext-draft").exists())

    def test_codex_sales_direct_install(self):
        with tempfile.TemporaryDirectory() as tmp:
            name = "zhul-sales-assistant"
            def run(command, *args, host="codex"):
                return subprocess.run([sys.executable, str(ROOT / "install.py"), command,
                                       "--host", host, "--scope", "project", "--project", tmp,
                                       *args], capture_output=True, text=True)
            select = ["--select", name]
            self.assertEqual(run("install", *select).returncode, 2)
            self.assertEqual(run("install", "--all", "--confirm").returncode, 2)
            self.assertEqual(run("install", *select, "--select", "sales-follow-up", "--confirm").returncode, 2)
            self.assertEqual(run("install", *select, "--confirm", host="claude-code").returncode, 2)
            result = run("install", *select, "--confirm")
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertEqual(json.loads(result.stdout)["entries"], [name])
            self.assertEqual(run("verify", *select).returncode, 0)
            self.assertEqual(run("uninstall", *select, "--confirm").returncode, 0)
            self.assertFalse((Path(tmp) / ".agents/skills" / name).exists())

    def test_other_hosts_keep_original_catalog_until_independent_review(self):
        name = "zhul-sales-assistant"
        self.assertEqual(lib.catalog(ROOT)[name], self.entries[name])
        self.assertNotEqual(lib.catalog(ROOT, include_codex_vnext=True)[name],
                            self.entries[name])

    def test_practice_payload_keeps_offline_frozen_and_three_gates(self):
        practice = self.entries["zhul-sales-assistant-practice"]
        offline = self.entries["zhul-sales-assistant"]
        for name in ("customer-message-analysis.md", "business-english-reply.md"):
            self.assertEqual(practice["references/" + name], offline["references/" + name])
        self.assertIn(b"no network", offline["SKILL.md"])
        self.assertIn(b"default Sandbox", practice["SKILL.md"])
        self.assertIn(b"actual host tool permission", practice["SKILL.md"])
        self.assertEqual(len(practice), 6)

    def test_practice_payload_requires_necessity_channel_and_context_gates(self):
        instructions = self.entries["zhul-sales-assistant-practice"]["references/practice-instructions.md"].decode("utf-8")
        for marker in (
            "v0.1.0-practice.2",
            "Necessity First",
            "Minimum Friction",
            "Channel Adaptation",
            "Context Isolation",
            "approved secure channel",
            "never request payment credentials",
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, instructions)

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

    def test_scripts_ship_to_native_hosts_by_name_and_pin_only(self):
        name, rel = "site-seo-geo-audit", "scripts/site_score.py"
        source = ROOT / "skills/domain" / name / rel
        native = lib.catalog(ROOT, include_scripts=True)
        self.assertEqual(native[name][rel], source.read_bytes())
        self.assertIn(b"scripts/site_score.py in its own scripts/ folder", native[name]["SKILL.md"])
        self.assertIn(b"Running it grants no other permission.", native[name]["SKILL.md"])
        # Upload packages and every other entry are untouched.
        self.assertNotIn(rel, self.entries[name])
        carriers = set(lib.SCRIPTS) | set(lib.ASSETS)
        self.assertEqual({k: v for k, v in native.items() if k not in carriers},
                         {k: v for k, v in self.entries.items() if k not in carriers})
        self.assertEqual([k for files in native.values() for k in files if k.startswith("scripts/")], [rel])
        self.assertEqual(lib.native_sales.blob(source.read_bytes()), lib.SCRIPTS[name]["site_score.py"])

    def test_unreviewed_or_changed_scripts_fail_closed(self):
        with patch.object(lib, "SCRIPTS", {}):
            with self.assertRaisesRegex(ValueError, "review new packaged script: site-seo-geo-audit"):
                lib.catalog(ROOT)
        with patch.object(lib, "SCRIPTS", {"site-seo-geo-audit": {"site_score.py": "0" * 40}}):
            with self.assertRaisesRegex(ValueError, "script pin mismatch"):
                lib.catalog(ROOT, include_scripts=True)
            with self.assertRaisesRegex(ValueError, "script pin mismatch"):
                lib.catalog(ROOT)
        with patch.object(lib, "SCRIPTS", {**lib.SCRIPTS, "first-principles": {"helper.py": "0" * 40}}):
            with self.assertRaisesRegex(ValueError, "review new packaged script: first-principles"):
                lib.catalog(ROOT)

    def test_site_assets_ship_to_every_host_by_path_and_pin_only(self):
        name = "b2b-inquiry-site"
        source = ROOT / "skills/domain" / name / "assets"
        on_disk = {p.relative_to(source).as_posix(): p.read_bytes() for p in source.rglob("*") if p.is_file()}
        self.assertEqual(set(on_disk), set(lib.ASSETS[name]))
        self.assertTrue({"README.md", "css/base.css", "css/styles.css", "css/layouts.css", "css/effects.css", "js/effects.js"} <= set(on_disk))
        native = lib.catalog(ROOT, include_scripts=True)
        self.assertEqual({k: v for k, v in native[name].items() if k.startswith("assets/")},
                         {"assets/" + k: v for k, v in on_disk.items()})
        self.assertIn(b"an assets/ folder of static files", native[name]["SKILL.md"])
        self.assertIn(b"nothing in them runs on this machine", native[name]["SKILL.md"])
        self.assertIn(b"leave fonts.css out", native[name]["SKILL.md"])
        # Upload packages carry the same assets and the same note, but never a script; no other entry gains assets.
        self.assertEqual({k: v for k, v in self.entries[name].items() if k.startswith("assets/")},
                         {"assets/" + k: v for k, v in on_disk.items()})
        self.assertEqual(self.entries[name], native[name])
        self.assertFalse([k for files in self.entries.values() for k in files if k.startswith("scripts/")])
        self.assertEqual([n for n, files in native.items() if any(k.startswith("assets/") for k in files)], [name])
        self.assertEqual([n for n, files in self.entries.items() if any(k.startswith("assets/") for k in files)], [name])
        for rel, raw in on_disk.items():
            self.assertEqual(lib.native_sales.blob(raw), lib.ASSETS[name][rel], rel)

    def test_unreviewed_or_changed_site_assets_fail_closed(self):
        name = "b2b-inquiry-site"
        with patch.object(lib, "ASSETS", {}):
            with self.assertRaisesRegex(ValueError, "review new packaged asset: " + name):
                lib.catalog(ROOT)
        missing = {k: v for k, v in lib.ASSETS[name].items() if k != "js/effects.js"}
        with patch.object(lib, "ASSETS", {name: missing}):
            with self.assertRaisesRegex(ValueError, "review new packaged asset: " + name):
                lib.catalog(ROOT, include_scripts=True)
        with patch.object(lib, "ASSETS", {name: {**lib.ASSETS[name], "js/effects.js": "0" * 40}}):
            with self.assertRaisesRegex(ValueError, "asset pin mismatch: " + name + "/js/effects.js"):
                lib.catalog(ROOT)

    def test_installed_site_assets_can_be_copied_into_a_site(self):
        name = "b2b-inquiry-site"
        entries = lib.selected(lib.catalog(ROOT, include_scripts=True), [name])
        with tempfile.TemporaryDirectory() as tmp:
            dest = lib.location("codex", "project", Path(tmp))
            lib.install(dest, entries)
            lib.verify(dest, entries)
            receipt = json.loads((dest / name / lib.RECEIPT).read_text(encoding="utf-8"))
            self.assertIn("assets/css/layouts.css", receipt["files"])
            site = Path(tmp) / "dist" / "assets"
            shutil.copytree(dest / name / "assets" / "css", site / "css")
            shutil.copytree(dest / name / "assets" / "js", site / "js")
            for rel in ("css/base.css", "css/styles.css", "css/layouts.css", "css/effects.css", "js/effects.js"):
                self.assertEqual((site / rel).read_bytes(), (ROOT / "skills/domain" / name / "assets" / rel).read_bytes())
            lib.verify(dest, entries)

    def test_installed_script_runs_outside_the_repository(self):
        name = "site-seo-geo-audit"
        entries = lib.selected(lib.catalog(ROOT, include_scripts=True), [name, "b2b-inquiry-site"])
        example = ROOT / "outputs/b2b-inquiry-site/examples/minimal"
        with tempfile.TemporaryDirectory() as tmp:
            dest = lib.location("claude-code", "project", Path(tmp))
            lib.install(dest, entries)
            lib.verify(dest, entries)
            receipt = json.loads((dest / name / lib.RECEIPT).read_text(encoding="utf-8"))
            self.assertIn("scripts/site_score.py", receipt["files"])
            report = Path(tmp) / "report.json"
            done = subprocess.run(
                [sys.executable, "-I", "-B", "scripts/site_score.py", str(example / "dist"), "--origin", "https://example.test",
                 "--routes", str(example / "routes.json"), "--json", str(report)],
                cwd=dest / name, capture_output=True, text=True, encoding="utf-8", errors="replace")
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertTrue(done.stdout.startswith("Gate: no blocker found in the files"))
            self.assertTrue(json.loads(report.read_text(encoding="utf-8"))["ready"])
            # Running it leaves the installed entry exactly as the receipt recorded it.
            lib.verify(dest, entries)
            (dest / name / "scripts/site_score.py").write_bytes(b"print('edited')")
            with self.assertRaises(ValueError):
                lib.verify(dest, entries)

    def test_installed_entries_are_readable_like_the_folder_they_sit_in(self):
        # A host may run its commands under a separate sandbox account. An entry that only its
        # owner can open is listed by the host and then cannot be read.
        base = Path(tempfile.gettempdir()) / ("zhul-access-" + os.urandom(6).hex())
        base.mkdir()
        self.addCleanup(shutil.rmtree, base, True)
        name = "first-principles"
        entries = lib.selected(self.entries, [name])
        dest = lib.location("codex", "project", base)
        lib.install(dest, entries)
        changed = {name: {**entries[name], "references/source.md": entries[name]["references/source.md"] + b"\n"}}
        probe = dest / "plain-folder"
        probe.mkdir()
        (probe / "SKILL.md").write_bytes(b"x")

        def access(path):
            if os.name != "nt":
                return oct(path.stat().st_mode & 0o777)
            done = subprocess.run(["icacls", str(path)], capture_output=True, text=True, errors="replace")
            self.assertEqual(done.returncode, 0, done.stderr)
            rows = done.stdout.replace(str(path), "", 1).splitlines()
            return sorted(row.strip() for row in rows if ":" in row and not row.lower().startswith("successfully"))

        def check(step):
            self.assertEqual(access(dest / name), access(probe), step + ": entry folder")
            self.assertEqual(access(dest / name / "SKILL.md"), access(probe / "SKILL.md"), step + ": entry file")

        check("install")
        lib.replace_or_remove(dest, changed)
        check("update")
        lib.replace_conflicts(dest, entries)
        check("replace")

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
            # The site assets travel in the upload package byte for byte, fonts included.
            name = "b2b-inquiry-site"
            source = ROOT / "skills/domain" / name / "assets"
            with ZipFile(out / (name + ".zip")) as z:
                packed = {n.removeprefix(name + "/assets/") for n in z.namelist() if n.startswith(name + "/assets/")}
                self.assertEqual(packed, set(lib.ASSETS[name]))
                self.assertEqual(len([n for n in packed if n.endswith(".woff2")]), 11)
                for rel in packed:
                    self.assertEqual(z.read(name + "/assets/" + rel), (source / rel).read_bytes(), rel)
            self.assertLess((out / (name + ".zip")).stat().st_size, 1_000_000)

if __name__ == "__main__":
    unittest.main()
