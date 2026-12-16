#!/usr/bin/env python3
"""Build the standalone Practice v0.2 manual-load Draft package."""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import tempfile
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[2]
TEMPLATE = Path(__file__).with_name("practice-v0.2-package-template")
PACKAGE_NAME = "zhul-sales-assistant-practice-v0.2-draft"
SOURCE_FILES = {
    "references/practice-instructions.md": ROOT / "applications/sales-assistant/practice-instructions.md",
    "references/permission-model.md": ROOT / "docs/capability-permission-model.md",
    "references/human-communication-standard.md": ROOT / "docs/human-communication-standard.md",
    "references/output-contract-v0.2.md": ROOT / "applications/sales-assistant/output-contract-candidate-v0.2.md",
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git_head(root: Path) -> str:
    return subprocess.check_output(["git", "-C", str(root), "rev-parse", "HEAD"], text=True).strip()


def build(output: Path, root: Path = ROOT, expected_commit: str | None = None) -> dict:
    root = root.resolve()
    output = output.resolve()
    if expected_commit and git_head(root) != expected_commit:
        raise SystemExit(f"commit mismatch: expected {expected_commit}, got {git_head(root)}")
    if output.exists():
        raise SystemExit(f"output exists: {output}")
    for rel, path in SOURCE_FILES.items():
        path = (root / path.relative_to(ROOT)).resolve()
        if not path.is_file():
            raise SystemExit(f"missing source: {path}")
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="practice-v02-") as tmp:
        staging = Path(tmp) / PACKAGE_NAME
        (staging / "references").mkdir(parents=True)
        for src in sorted(TEMPLATE.iterdir()):
            if src.is_file():
                shutil.copy2(src, staging / src.name)
        for rel, source in SOURCE_FILES.items():
            shutil.copy2(source, staging / rel)
        files = {}
        for path in sorted(staging.rglob("*")):
            if path.is_file():
                files[path.relative_to(staging).as_posix()] = sha256(path)
        manifest = {
            "package": PACKAGE_NAME,
            "contract": "sales-assistant-output-contract/0.2-candidate",
            "source_commit": git_head(root),
            "files": files,
            "frozen_entry_unchanged": True,
            "auto_activate": False,
        }
        (staging / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
        files["manifest.json"] = sha256(staging / "manifest.json")
        with ZipFile(output, "w", ZIP_DEFLATED) as archive:
            for path in sorted(staging.rglob("*")):
                if path.is_file():
                    arcname = f"{PACKAGE_NAME}/{path.relative_to(staging).as_posix()}"
                    entry = ZipInfo(arcname, date_time=(2026, 1, 1, 0, 0, 0))
                    entry.compress_type = ZIP_DEFLATED
                    entry.external_attr = 0o100644 << 16
                    archive.writestr(entry, path.read_bytes())
    return {"output": str(output), "sha256": sha256(output), "source_commit": git_head(root), "files": files}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--source-root", type=Path, default=ROOT)
    parser.add_argument("--expected-commit")
    args = parser.parse_args()
    print(json.dumps(build(args.output, args.source_root, args.expected_commit), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
