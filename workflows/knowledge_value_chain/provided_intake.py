"""Explicit local UTF-8 intake for real knowledge pilots; no network or write to Git."""
import argparse
import json
from pathlib import Path
import sys
import bridge

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",type=Path,required=True)
    p.add_argument("--source-id",required=True)
    p.add_argument("--confirm-local-read",action="store_true")
    p.add_argument("--confirm-knowledge-non-sensitive",action="store_true")
    p.add_argument("--out",type=Path,required=True)
    args=p.parse_args()
    try:
        bridge.pipeline.check_output(args.out)
        bridge.need(args.confirm_local_read and args.confirm_knowledge_non_sensitive,"explicit scope required")
        data=bridge.read_local(args.input.parent,args.input.name,bridge.intake.MAX_BYTES)
        rec=bridge.provided_record(args.source_id,data)
        args.out.mkdir(mode=0o700,parents=False,exist_ok=False)
        (args.out/"source-text.txt").write_bytes(data)
        (args.out/"source-record.json").write_text(json.dumps(rec,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        print("Source record SHA-256: "+bridge.canonical_digest(rec))
        print("Text SHA-256: "+rec["text_sha256"])
        print("Supplied text only; no original-medium or rights verification.")
        return 0
    except (ValueError,TypeError,OSError,UnicodeError) as exc:
        print("Blocked: "+type(exc).__name__,file=sys.stderr)
        return 2

if __name__=="__main__":
    raise SystemExit(main())
