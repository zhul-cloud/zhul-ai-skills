"""Read-only Fouwell SOP byte identity preflight, not approval or loading."""
import argparse
import hashlib
import json
from pathlib import Path

MANIFEST = Path(__file__).resolve().parents[1] / "profiles/enterprise/fouwell/enterprise-knowledge-pack.json"


def verify_sources(root, sources):
    root = Path(root)
    results = []
    for item in sources:
        name = item["filename"]
        if not name or name in (".", "..") or Path(name).name != name or "/" in name or "\\" in name:
            raise ValueError("invalid manifest filename")
        path = root / name
        observed = None
        if root.is_symlink() or path.is_symlink():
            status = "symlink-rejected"
        elif not path.is_file():
            status = "missing"
        else:
            try:
                digest = hashlib.sha256()
                with path.open("rb") as handle:
                    for block in iter(lambda: handle.read(65536), b""):
                        digest.update(block)
                observed = digest.hexdigest()
                status = "matched" if observed == item["expected_sha256"] else "mismatch"
            except OSError:
                status = "unreadable"
        results.append({"source_id": item["id"], "status": status,
                        "observed_sha256": observed})
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir", required=True, type=Path)
    args = parser.parse_args()
    sources = json.loads(MANIFEST.read_text(encoding="utf-8"))["sources"]
    results = verify_sources(args.source_dir, sources)
    print(json.dumps({"identity_only": True, "results": results}, ensure_ascii=False))
    return 0 if len(results) == 5 and all(r["status"] == "matched" for r in results) else 2


if __name__ == "__main__":
    raise SystemExit(main())
