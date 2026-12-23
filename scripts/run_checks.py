"""Run offline engineering checks; temporary demo outputs are always cleaned."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SUITES = (
    "evals/tests", "runtime/tests", "scripts/tests",
    "outputs/customer-due-diligence/tests", "inputs/customer-due-diligence/tests",
    "outputs/b2b-inquiry-site/tests", "inputs/b2b-inquiry-site/tests",
    "workflows/customer-due-diligence/tests", "applications/tests",
    "hosts/chatgpt/tests", "hosts/tests", "distribution/tests", "workflows/tests",
)


def run(*args):
    print("Running:", " ".join(map(str, args)), flush=True)
    subprocess.run([sys.executable, *map(str, args)], cwd=ROOT, check=True)


def main():
    os.environ["PYTHONUTF8"] = "1"
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
    if os.environ.get("RUNNER_TEMP"):
        # Child unittest processes use the same real job temp directory as demos.
        for name in ("TMPDIR", "TEMP", "TMP"):
            os.environ[name] = os.environ["RUNNER_TEMP"]
    try:
        run("scripts/validate.py")
        run("scripts/validate_docs.py")
        run("scripts/audit_visual_assets.py")
        for suite in SUITES:
            run("-m", "unittest", "discover", "-s", suite, "-v")
        with tempfile.TemporaryDirectory(prefix="zhul-checks-", dir=os.environ.get("RUNNER_TEMP")) as tmp:
            out = Path(tmp)
            run("workflows/knowledge_value_chain/pipeline.py",
                "workflows/knowledge_value_chain/fixtures/manifest.json", "--out", out / "pipeline")
            run("workflows/knowledge_value_chain/content_product_demo.py", "--out", out / "mock")
            run("workflows/knowledge_value_chain/content_product_demo.py", "--provided", "--out", out / "provided")
    except subprocess.CalledProcessError as exc:
        return exc.returncode
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
