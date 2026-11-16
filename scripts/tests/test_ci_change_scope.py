"""The CI scope decision must never drop a job that a change could break."""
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
    def test_narrative_only_changes_need_no_matrix(self):
        paths = ["docs/roadmap.md", "context/HANDOVER.md", "CHANGELOG.md", "research/evaluations/report.md",
                 "docs/assets/architecture/target-architecture.svg"]
        self.assertEqual(scope.level(paths), "none")
        self.assertEqual(scope.plan(paths, "pull_request"), [])

    def test_content_changes_run_one_linux_job(self):
        for path in ("skills/core/first-principles/SKILL.md", "applications/sales-assistant/README.md",
                     "knowledge/sales/README.md", "registry/skills.json", "evals/datasets/first-principles.json",
                     "evals/README.md", "docs/data.json", *sorted(scope.RUNTIME_DOCS)):
            with self.subTest(path=path):
                self.assertEqual(scope.level([path]), "linux")
                self.assertEqual(scope.level(["docs/roadmap.md", path]), "linux")
                self.assertEqual(scope.plan([path], "pull_request"), [scope.LINUX_PRIMARY])

    def test_code_and_configuration_changes_also_run_windows(self):
        for path in ("install.py", "distribution/manager.py", "scripts/ci_change_scope.py",
                     ".github/workflows/validate.yml", ".gitattributes", ".gitignore",
                     "inputs/customer-due-diligence/requirements.txt", "docs/new-script.py",
                     "research/tool.sh", "context/x.txt", "README.md.bak", "VERSION",
                     ".github/dependabot.json"):
            with self.subTest(path=path):
                self.assertEqual(scope.level([path]), "all")
                self.assertEqual(scope.level(["skills/core/first-principles/SKILL.md", path]), "all")
                self.assertEqual(scope.plan([path], "pull_request"), [scope.LINUX_PRIMARY, scope.WINDOWS])

    def test_unknown_change_list_is_treated_as_code(self):
        for paths in ([], ["", "  "]):
            with self.subTest(paths=paths):
                self.assertEqual(scope.level(paths), "all")
                self.assertEqual(scope.plan(paths, "pull_request"), [scope.LINUX_PRIMARY, scope.WINDOWS])

    def test_main_and_manual_runs_are_never_reduced(self):
        for event in ("push", "workflow_dispatch", "schedule", ""):
            for paths in ([], ["docs/roadmap.md"], ["install.py"]):
                with self.subTest(event=event, paths=paths):
                    self.assertEqual(scope.plan(paths, event), scope.FULL)
        self.assertEqual({(x["os"], x["python"]) for x in scope.FULL},
                         {("ubuntu-latest", "3.12"), ("ubuntu-latest", "3.13"), ("windows-latest", "3.13")})

    def test_command_line_prints_the_matrix_as_json(self):
        cases = (("docs/roadmap.md\n", "pull_request", []),
                 ("skills/core/first-principles/SKILL.md\n", "pull_request", [scope.LINUX_PRIMARY]),
                 ("docs/roadmap.md\ninstall.py\n", "pull_request", [scope.LINUX_PRIMARY, scope.WINDOWS]),
                 ("", "pull_request", [scope.LINUX_PRIMARY, scope.WINDOWS]),
                 ("docs/roadmap.md\n", "push", scope.FULL))
        for stdin, event, expected in cases:
            with self.subTest(stdin=stdin, event=event):
                done = subprocess.run([sys.executable, str(ROOT / "scripts/ci_change_scope.py"), "--event", event],
                                      input=stdin, capture_output=True, text=True, encoding="utf-8", timeout=30)
                self.assertEqual(done.returncode, 0, done.stderr)
                self.assertEqual(json.loads(done.stdout), expected)
                self.assertTrue(done.stdout.strip().startswith("[") and done.stdout.strip().endswith("]"))

    def test_missing_event_is_an_error(self):
        done = subprocess.run([sys.executable, str(ROOT / "scripts/ci_change_scope.py")], input="docs/roadmap.md\n",
                              capture_output=True, text=True, encoding="utf-8", timeout=30)
        self.assertNotEqual(done.returncode, 0)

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
