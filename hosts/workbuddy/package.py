"""Build a candidate WorkBuddy ZIP from a reviewed universal export; never install."""
import argparse
import json
import stat
import sys
import zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"hosts"))
import universal as u

def expected(bundle,allow_draft=False):
    bundle=Path(bundle)
    u.require(not bundle.is_symlink() and all(not p.is_symlink() for p in bundle.rglob("*")),"symlinks")
    u.verify(bundle)
    m=json.loads((bundle/"manifest.json").read_text(encoding="utf-8"))
    u.require(m["host"]=="workbuddy" and m["application_id"]=="customer-due-diligence","wrong host/app")
    for status in [m["application_status"],*[r["status"] for r in m["files"] if "skill" in r]]:
        u.require(status in {"verified","released"} or (allow_draft and status=="draft"),"draft opt-in required")
    prefix=u.TARGETS["workbuddy"]+"/"
    data={}
    for row in m["files"]:
        name=row["file"]
        u.require(name.startswith(prefix),"path")
        raw=(bundle/name).read_bytes()
        u.require(len(raw)<=1_000_000 and u.digest(raw)==row["sha256"],"invalid asset")
        data[name[len(prefix):]]=raw
    return data
def check_zip(data,path):
    with zipfile.ZipFile(path) as z:
        rows=z.infolist()
        u.require(len(rows)==len(data) and {r.filename for r in rows}==set(data),"ZIP contents mismatch")
        for row in rows:
            u.require(not row.is_dir() and not stat.S_ISLNK(row.external_attr>>16) and row.file_size==len(data[row.filename]),"invalid ZIP entry")
            u.require(z.read(row)==data[row.filename],"ZIP bytes mismatch")
    return True
def pack(bundle,out,allow_draft=False):
    data=expected(bundle,allow_draft)
    out=Path(out)
    u.require(out.suffix.lower()==".zip","ZIP extension")
    with zipfile.ZipFile(out,"x",compression=zipfile.ZIP_DEFLATED) as z:
        for name,raw in sorted(data.items()):
            item=zipfile.ZipInfo(name,date_time=(1980,1,1,0,0,0))
            item.compress_type=zipfile.ZIP_DEFLATED
            item.external_attr=(stat.S_IFREG|0o644)<<16
            z.writestr(item,raw)
    check_zip(data,out)
    return {"status":"packaged","sha256":u.digest(out.read_bytes()),"installation":"not-run","host_validation":"not-run"}
def verify(bundle,path):
    return check_zip(expected(bundle,True),path)
def main():
    p=argparse.ArgumentParser();sub=p.add_subparsers(dest="cmd",required=True)
    a=sub.add_parser("pack");a.add_argument("--bundle",required=True,type=Path);a.add_argument("--out",required=True,type=Path);a.add_argument("--allow-draft",action="store_true")
    a=sub.add_parser("verify");a.add_argument("--bundle",required=True,type=Path);a.add_argument("--zip",required=True,type=Path)
    args=p.parse_args()
    try:
        if args.cmd=="pack":result=pack(args.bundle,args.out,args.allow_draft)
        else:verify(args.bundle,args.zip);result={"status":"integrity-checked","installation":"not-run"}
        print(json.dumps(result));return 0
    except Exception as exc:
        print(json.dumps({"status":"blocked","error_type":type(exc).__name__}));return 2
if __name__=="__main__":raise SystemExit(main())
