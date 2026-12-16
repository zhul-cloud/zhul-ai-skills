"""Install the three Codex assistants in a disposable project only."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import install

NAMES = ("zhul-sales-assistant", "zhul-knowledge-assistant", "zhul-content-assistant")


class CodexReleaseTests(unittest.TestCase):
    def test_direct_entries_and_references(self):
        entries = install.catalog(include_codex_vnext=True)
        for name in NAMES:
            entry = entries[name]["SKILL.md"].decode()
            self.assertIn("name: " + name + "\n", entry)
            self.assertNotIn("Draft", entry)
            self.assertNotIn("尚未实现", entry)
            self.assertIn("v0.1.0", entry)
        self.assertIn("knowledge-evaluator.md", entries[NAMES[1]]["SKILL.md"].decode())
        self.assertIn("公众号", entries[NAMES[2]]["SKILL.md"].decode())
        self.assertIn("references/sales-conversation-conversation-model.md",
                      entries[NAMES[0]]["SKILL.md"].decode())
        for name in NAMES[1:]:
            self.assertIn(b"Draft consent", install.catalog()[name]["SKILL.md"])

    def test_suite_lifecycle(self):
        with tempfile.TemporaryDirectory() as tmp:
            def run(action, *args, host="codex"):
                return subprocess.run([sys.executable, str(ROOT / "install.py"), action,
                                       "--host", host, "--scope", "project", "--project", tmp,
                                       *args], capture_output=True, text=True)
            suite = ("--assistants", "--confirm")
            self.assertNotEqual(run("install", "--assistants").returncode, 0)
            self.assertNotEqual(run("install", *suite, host="claude-code").returncode, 0)
            self.assertNotEqual(run("install", *suite, "--all").returncode, 0)
            for action in ("install", "install", "verify", "update", "verify", "uninstall"):
                result = run(action, *suite)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertEqual(set(json.loads(result.stdout.splitlines()[-1])["entries"]), set(NAMES))
            directory = Path(tmp) / ".agents/skills"
            self.assertFalse(list(directory.iterdir()))
            for name in NAMES:
                self.assertEqual(run("install", "--select", name, "--confirm").returncode, 0)
            self.assertEqual({p.name for p in directory.iterdir()}, set(NAMES))

    def test_previous_managed_entries_are_recoverable(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = install.location("codex", "project", project=tmp)
            old = install.selected(install.catalog(), NAMES)
            new = install.selected(install.catalog(include_codex_vnext=True), NAMES)
            install.install(directory, old)
            with self.assertRaises(ValueError):
                install.install(directory, new)
            install.verify(directory, old)
            archive = install.replace_or_remove(directory, new)
            install.verify(Path(archive), old)
            install.verify(directory, new)
