"""Install the frozen sales MVP locally or build a manual upload ZIP.

No network, host execution, credentials, global installation or overwrite.
Reuse the existing frozen native sales payload and distribution path guard.
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "distribution"))
sys.path.insert(0, str(ROOT / "hosts/chatgpt"))
import manager
import native_sales as sales

NATIVE = manager.NATIVE

def destination(project, host):
    manager.require(host in NATIVE, "unsupported native host")
    project = manager.checked_path(project)
    manager.require(project.is_dir(), "existing project required")
    dest = manager.checked_path(project / NATIVE[host] / sales.NAME, project)
    return project, dest

def expected(root):
    return {name.split("/", 1)[1]: raw for name, raw in sales.payload(root).items()}

def verify(project, host, root=ROOT):
    _, dest = destination(project, host)
    data = expected(root)
    manager.require(manager.tree(dest) == {k: manager.sha(v) for k, v in data.items()},
                    "installed skill differs from frozen package")
    return {"status": "files-verified", "host": host, "path": str(dest),
            "version": "0.1.0", "host_validation": "not-run"}

def install(project, host, allow_draft=False, confirm=False, root=ROOT):
    manager.require(allow_draft and confirm, "explicit confirmation and Draft opt-in required")
    project, dest = destination(project, host)
    data = expected(root)
    manager.require(not dest.exists(), "existing skill; no overwrite")
    dest.parent.mkdir(parents=True, exist_ok=True)
    manager.checked_path(dest, project)
    dest.mkdir(exist_ok=False)
    # Exclusive creation only: on failure leave the partial directory for inspection.
    # Never recursively delete or overwrite files supplied by the operator.
    for name, raw in sorted(data.items()):
        target = manager.checked_path(dest / name, project)
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("xb") as stream:
            stream.write(raw)
    return verify(project, host, root)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="command", required=True)
    for cmd in ("install", "verify"):
        sub = subs.add_parser(cmd)
        sub.add_argument("--host", required=True, choices=NATIVE)
        sub.add_argument("--project", required=True, type=Path)
        if cmd == "install":
            sub.add_argument("--allow-draft", action="store_true")
            sub.add_argument("--confirm", action="store_true")
    a = parser.parse_args()
    try:
        result = (install(a.project, a.host, a.allow_draft, a.confirm)
                  if a.command == "install" else verify(a.project, a.host))
    except (ValueError, OSError, KeyError) as exc:
        print(json.dumps({"status": "blocked", "reason": str(exc)}, ensure_ascii=False))
        return 2
    print(json.dumps(result, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
