"""Build deterministic, data-only Codex ZIPs from a clean, pinned checkout."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import install


def build(out, expected_commit):
    def git(*args):
        return subprocess.check_output(["git", "-C", str(ROOT), *args], text=True).strip()

    install.need(git("rev-parse", "HEAD") == expected_commit, "source revision mismatch")
    install.need(not git("status", "--porcelain"), "clean checkout required")
    manifest = json.loads(install.read(ROOT, "registry/codex-assistants.json"))
    version = install.read(ROOT, "VERSION").decode().strip()
    install.need(version == manifest["version"] and tuple(manifest["entries"]) == install.ASSISTANTS,
                 "release registry mismatch")
    entries = install.selected(install.catalog(include_codex_vnext=True), install.ASSISTANTS)
    manifest.update(source_commit=expected_commit, files={}, packages={})
    out.mkdir(parents=True, exist_ok=False)
    with tempfile.TemporaryDirectory() as tmp:
        directory = Path(tmp).resolve() / "skills"
        install.install(directory, entries)
        install.verify(directory, entries)
        for name, files in entries.items():
            install.need(("v" + version).encode() in files["SKILL.md"], "entry version mismatch")
            for rel in sorted([*files, install.RECEIPT]):
                install.need(rel == install.RECEIPT or rel.endswith(".md"), "unexpected payload")
                path = name + "/" + rel
                manifest["files"][path] = install.sha((directory / path).read_bytes())
        for slug in ("zhul-codex-assistants", *entries):
            archive = out / f"{slug}-v{version}.zip"
            with ZipFile(archive, "x") as z:
                for path in manifest["files"]:
                    if slug in entries and not path.startswith(slug + "/"):
                        continue
                    info = ZipInfo(path)
                    info.create_system = 3
                    info.external_attr = 0o100644 << 16
                    z.writestr(info, (directory / path).read_bytes())
            manifest["packages"][archive.name] = install.sha(archive.read_bytes())
    record = out / "manifest.json"
    record.write_bytes((json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode())
    sums = {**manifest["packages"], record.name: install.sha(record.read_bytes())}
    (out / "SHA256SUMS").write_bytes("".join(f"{v}  {k}\n" for k, v in sorted(sums.items())).encode())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--expected-commit", required=True)
    args = parser.parse_args()
    build(args.out, args.expected_commit)
