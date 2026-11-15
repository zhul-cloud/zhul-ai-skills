"""Explicit candidate: use the reviewed original WeChat Reader parser locally.
Never execute its main(), fetch_once(), installer, or remote URL.
The existing ZHUL transport and strict text contract remain authoritative.
"""
from __future__ import annotations
import argparse
import hashlib
import importlib.util
from pathlib import Path
import sys
import types

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
UPSTREAM_BLOB = "883e63e36cdc9ccfc64042cbec9b96f8d0d1476b"
UPSTREAM_REVISION = "0d5b167239f135934dced0411b0fb887d35bf9be"
UPSTREAM_SHA256 = "0f5375568d7547972387b502b548cd41f202e7924288e182c3c195af8c8ce979"
MAX_SCRIPT = 100_000

def local_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

intake = local_module("candidate_intake", HERE / "online_intake.py")
adapted = local_module("candidate_adapted_reader", HERE / "wechat_reader.py")

def pinned_reader(path):
    """Only the exact statically reviewed bytes; no runtime download or CLI.
    Execute those bytes rather than re-opening the path after checking the pin.
    Actual host isolation and approval are separate from this integrity check.
    """
    path = Path(path)
    if not path.is_absolute() or path.is_symlink() or not path.is_file():
        raise intake.IntakeError("upstream candidate dependency unavailable")
    if path.resolve().is_relative_to(ROOT):
        raise intake.IntakeError("upstream candidate dependency unavailable")
    with path.open("rb") as f:
        data = f.read(MAX_SCRIPT + 1)
    blob = hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()
    if (len(data) > MAX_SCRIPT or blob != UPSTREAM_BLOB
            or hashlib.sha256(data).hexdigest() != UPSTREAM_SHA256):
        raise intake.IntakeError("upstream candidate dependency mismatch")
    # This exact revision has imports, constants, definitions and guarded main only.
    # No arbitrary path or source is loaded without the immutable byte check.
    name = "_zhul_pinned_reader"
    mod = types.ModuleType(name)
    mod.__file__ = str(path)
    sys.modules[name] = mod
    try:
        exec(compile(data, str(path), "exec"), mod.__dict__)
        if mod.VERSION != "1.0.1":
            raise intake.IntakeError("upstream candidate dependency mismatch")
        return mod
    finally:
        sys.modules.pop(name, None)

def extractor(reader):
    def parse(media, data):
        # Independently preserve existing strict structure/visibility and access
        # checks. This comparison is intentional during candidate evaluation.
        expected = intake.parse_wechat(media, data)
        html = data.decode("utf-8-sig")
        if reader.looks_like_verification(html):
            raise intake.IntakeError("platform verification/deletion page")
        # Call original ArticleParser directly; supply the existing minimal
        # plain-text writer rather than emitting Markdown resource destinations.
        parser = reader.ArticleParser()
        parser.writer = adapted.TextWriter()
        parser.feed(html)
        parser.close()
        actual = parser.writer.output()
        if not parser.found_content or parser.in_content or actual != expected:
            raise intake.IntakeError("upstream candidate text comparison mismatch")
        return actual
    return parse

def main():
    # Candidate-only preflight. No source request before immutable dependency
    # verification and explicit review declaration.
    p = argparse.ArgumentParser(add_help=False, allow_abbrev=False)
    p.add_argument("--upstream-script", type=Path, required=True)
    p.add_argument("--confirm-implementation-review", action="store_true")
    args, rest = p.parse_known_args()
    if not args.confirm_implementation_review:
        print("Blocked: implementation review required.", file=sys.stderr)
        return 2
    try:
        reader = pinned_reader(args.upstream_script)
    except (OSError, ValueError, AttributeError, SyntaxError):
        print("Blocked: pinned upstream dependency unavailable or mismatched.", file=sys.stderr)
        return 2
    # All existing source validation, bounded single GET, output and diagnostics.
    return intake.main(argv=rest, wechat_parser=extractor(reader))

if __name__ == "__main__":
    raise SystemExit(main())
