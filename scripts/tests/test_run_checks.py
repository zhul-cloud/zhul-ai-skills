"""Exercise the CI entry point's failure exit and stop boundary in a temporary repo."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]


class CheckRunnerTests(unittest.TestCase):
    def test_first_failure_exits_without_running_later_checks(self):
        with tempfile.TemporaryDirectory(prefix="zhul-runner-") as tmp:
            scripts = Path(tmp) / "scripts"
            scripts.mkdir()
            (scripts / "run_checks.py").write_bytes((ROOT / "scripts/run_checks.py").read_bytes())
            (scripts / "validate.py").write_bytes(b"raise SystemExit(7)\n")
            (scripts / "validate_docs.py").write_bytes(
                b"from pathlib import Path\nPath('should-not-exist').write_text('unexpected')\n")
            result = subprocess.run([sys.executable, str(scripts / "run_checks.py")],
                                    env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
                                    capture_output=True, timeout=30)
            self.assertEqual(result.returncode, 7, result.stderr)
            self.assertFalse((Path(tmp) / "should-not-exist").exists())

    def test_visual_audit_failure_stops_before_suites_and_demos(self):
        with tempfile.TemporaryDirectory(prefix="zhul-runner-") as tmp:
            scripts = Path(tmp) / "scripts"
            scripts.mkdir()
            (scripts / "run_checks.py").write_bytes((ROOT / "scripts/run_checks.py").read_bytes())
            for name in ("validate.py", "validate_docs.py"):
                (scripts / name).write_bytes(b"raise SystemExit(0)\n")
            (scripts / "audit_visual_assets.py").write_bytes(b"raise SystemExit(9)\n")
            result = subprocess.run([sys.executable, str(scripts / "run_checks.py")],
                                    env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
                                    capture_output=True, timeout=30)
            self.assertEqual(result.returncode, 9, result.stderr)
            self.assertNotIn(b"unittest", result.stdout)
            self.assertNotIn(b"pipeline.py", result.stdout)
