"""The CI scope decision must never skip the matrix for files that code reads."""
import json
from pathlib import Path
import re
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import ci_change_scope as scope

DOC_PATH = re.compile(r"""["']((?:docs|context|research)/[^"'\s]+\.md)["']""")
# These two scripts only check that documentation exists and links resolve;
# the light CI job runs both on every change, so their paths stay narrative.
STATIC_ONLY = {"scripts/validate_docs.py", "scripts/audit_visual_assets.py"}


def tracked(*patterns):
    out = subprocess.run(["git", "ls-files", "-z", *patterns], cwd=ROOT, capture_output=True, check=True).stdout
    return [p for p in out.decode("utf-8").split("\0") if p]


class ChangeScopeTests(unittest.TestCase):
    def test_narrative_only_changes_skip_the_matrix(self):
        self.assertFalse(scope.full_matrix(["docs/roadmap.md", "context/HANDOVER.md", "CHANGELOG.md",
                                            "research/evaluations/report.md",
                                            "docs/assets/architecture/target-architecture.svg"]))

    def test_packaged_or_pinned_documentation_runs_the_matrix(self):
        for path in sorted(scope.RUNTIME_DOCS):
            with self.subTest(path=path):
                self.assertTrue(scope.full_matrix([path]))
                self.assertTrue(scope.full_matrix(["docs/roadmap.md", path]))

    def test_non_documentation_runs_the_matrix(self):
        for path in ("skills/core/first-principles/SKILL.md", "applications/sales-assistant/README.md",
                     "knowledge/sales/README.md", "registry/skills.json", "install.py",
                     ".github/workflows/validate.yml", "scripts/ci_change_scope.py",
                     "docs/new-script.py", "docs/data.json", "research/tool.sh", "context/x.txt",
                     "README.md.bak", "evals/README.md"):
            with self.subTest(path=path):
                self.assertTrue(scope.full_matrix([path]))

    def test_unknown_change_list_runs_the_matrix(self):
        self.assertTrue(scope.full_matrix([]))
        self.assertTrue(scope.full_matrix(["", "  "]))

    def test_command_line_matches_function(self):
        for stdin, expected in (("docs/roadmap.md\n", "false"), ("docs/roadmap.md\ninstall.py\n", "true"), ("", "true")):
            with self.subTest(stdin=stdin):
                done = subprocess.run([sys.executable, str(ROOT / "scripts/ci_change_scope.py")], input=stdin,
                                      capture_output=True, text=True, encoding="utf-8", timeout=30)
                self.assertEqual((done.returncode, done.stdout.strip()), (0, expected))

    def test_every_documentation_path_read_by_code_is_listed(self):
        referenced = set()
        for name in tracked("*.py"):
            if "/tests/" in name or name in STATIC_ONLY:
                continue
            referenced.update(DOC_PATH.findall((ROOT / name).read_text(encoding="utf-8")))
        missing = {p for p in referenced if (ROOT / p).is_file()} - scope.RUNTIME_DOCS
        self.assertEqual(missing, set(), "code reads documentation that may skip the CI matrix")

    def test_every_pinned_documentation_path_is_listed(self):
        pinned = set()
        for name in tracked("*.json"):
            try:
                text = json.dumps(json.loads((ROOT / name).read_text(encoding="utf-8")))
            except (ValueError, UnicodeDecodeError):
                continue
            pinned.update(DOC_PATH.findall(text))
        missing = {p for p in pinned if (ROOT / p).is_file()} - scope.RUNTIME_DOCS
        self.assertEqual(missing, set(), "a manifest pins documentation that may skip the CI matrix")


if __name__ == "__main__":
    unittest.main()
