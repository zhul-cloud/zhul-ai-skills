"""Explicit, project-scoped native skill deployment. No host process or network."""
import argparse
import hashlib
import json
import os
import re
import shutil
import stat
import sys
import tempfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"hosts"))
import universal as u

NATIVE={"claude-code":".claude/skills","codex":".agents/skills"}
RECEIPT=".zhul-distribution.json"
def require(ok,message):
    if not ok:raise ValueError(message)
def sha(raw):return hashlib.sha256(raw).hexdigest()
def checked_path(path,root=None):
    path=Path(path).absolute()
    # Canonicalize parents outside the explicit root (e.g. macOS /tmp), but never
    # resolve away links at the selected root or within its managed subtree.
    parts=[path]
    if root is not None:
        root=Path(root).resolve()
        require(path.is_relative_to(root),"path outside root")
        parts=[root]
        for part in path.relative_to(root).parts:parts.append(parts[-1]/part)
    for part in parts:
        try:info=part.lstat()
        except FileNotFoundError:continue
        require(not stat.S_ISLNK(info.st_mode) and
                not (getattr(info,"st_file_attributes",0)&getattr(stat,"FILE_ATTRIBUTE_REPARSE_POINT",0x400)),
                "linked or reparse path prohibited")
    if root is not None:
        require(path.resolve().is_relative_to(Path(root).resolve()),"path outside root")
    return path.resolve()
def read_json(path):
    path=checked_path(path)
    require(path.is_file() and path.stat().st_size<=1_000_000,"invalid metadata")
    def pairs(items):
        result={}
        for k,v in items:
            require(k not in result,"duplicate key");result[k]=v
        return result
    return json.loads(path.read_text(encoding="utf-8"),object_pairs_hook=pairs)
def tree(path):
    path=checked_path(path)
    require(path.is_dir(),"invalid directory")
    result={}
    pending=[path]
    while pending:
        for p in pending.pop().iterdir():
            checked_path(p,path)
            if p.is_dir():
                pending.append(p)
                continue
            require(p.is_file() and p.stat().st_size<=1_000_000,"invalid payload")
            result[p.relative_to(path).as_posix()]=sha(p.read_bytes())
    return result
def canonical(value):
    return json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()
def bundle_data(bundle,allow_draft=False):
    bundle=checked_path(bundle)
    require(bundle.is_dir(),"bundle directory")
    tree(bundle)
    u.verify(bundle)
    m=read_json(bundle/"manifest.json")
    host=m["host"]
    require(host in NATIVE,"ChatGPT requires manual deployment")
    require(m["application_id"]=="customer-due-diligence","unsupported app")
    require(bool(re.fullmatch(r"\d+\.\d+\.\d+",m["application_version"])),"version")
    require(m["application_status"] in {"verified","released"} or (allow_draft and m["application_status"]=="draft"),"draft opt-in required")
    prefix=NATIVE[host]+"/"+u.SKILL+"/"
    files={r["file"][len(prefix):]:r["sha256"] for r in m["files"]}
    for row in m["files"]:
        if "skill" in row:
            require(row["status"] in {"verified","released"} or (allow_draft and row["status"]=="draft"),"skill status")
    require(tree(bundle/prefix)==files,"payload mismatch")
    receipt={"protocol":"zhul-distribution-v0.1","host":host,"application_id":m["application_id"],
             "version":m["application_version"],"application_status":m["application_status"],
             "bundle_id":sha(canonical(m)),"files":files,"manifest":m,"host_validation":"not-run"}
    return bundle/prefix,receipt
def location(project,host):
    require(host in NATIVE,"unsupported host")
    project=checked_path(project)
    require(project.is_dir(),"explicit existing project required")
    project=project.resolve()
    path=project
    for part in Path(NATIVE[host]).parts:
        path=path/part
        checked_path(path,project)
        require(not path.exists() or path.is_dir(),"unsafe destination")
    dest=path/u.SKILL
    checked_path(dest,project)
    return project,dest
def inspect_installed(dest,host):
    dest=checked_path(dest)
    r=read_json(dest/RECEIPT)
    require(r["protocol"]=="zhul-distribution-v0.1" and r["host"]==host and r["application_id"]=="customer-due-diligence","not managed")
    require(r["bundle_id"]==sha(canonical(r["manifest"])),"manifest changed")
    m=r["manifest"]
    require(m["host"]==host and m["application_id"]==r["application_id"] and m["application_version"]==r["version"] and m["application_status"]==r["application_status"],"receipt mismatch")
    prefix=NATIVE[host]+"/"+u.SKILL+"/"
    expected={"SKILL.md"}|{"references/"+n for n in (*u.ASSETS,"project-instructions.txt")}
    rows=m["files"]
    require(all(x["file"].startswith(prefix) for x in rows),"manifest paths")
    files={x["file"][len(prefix):]:x["sha256"] for x in rows}
    require(len(rows)==len(expected) and set(files)==expected and files==r["files"],"receipt files")
    actual=tree(dest);actual.pop(RECEIPT,None)
    require(actual==files,"installed files changed; no overwrite")
    return r
def status(project,host):
    _,dest=location(project,host)
    if not dest.exists():return {"status":"not-installed","host":host}
    r=inspect_installed(dest,host)
    return {"status":"files-verified","host":host,"version":r["version"],"bundle_id":r["bundle_id"],"host_validation":"not-run"}
def history_dir(project,host):
    # Host cannot discover archived skills under this directory.
    require(host in NATIVE,"unsupported host")
    project=checked_path(project)
    path=project
    for part in (".zhul-distribution",host,u.SKILL):
        path=path/part
        checked_path(path,project)
        require(not path.exists() or path.is_dir(),"unsafe archive path")
    path.mkdir(parents=True,exist_ok=True)
    return path
def snapshot(dest,archive,r,host):
    tree(dest)
    archive=checked_path(archive)
    target=checked_path(archive/r["bundle_id"],archive)
    if target.exists():
        require(inspect_installed(target,host)==r,"archive conflict")
    else:
        shutil.copytree(dest,target)
        require(inspect_installed(target,host)==r,"archive verification")
    return target
def replace_directory(dest,source,receipt,host):
    dest=checked_path(dest)
    tree(source)
    dest.parent.mkdir(parents=True,exist_ok=True)
    # Stage on same filesystem; restore prior directory on handled rename failure.
    with tempfile.TemporaryDirectory(prefix=".zhul-stage-",dir=dest.parent.parent) as tmp:
        stage=Path(tmp)/"new";old=Path(tmp)/"old"
        shutil.copytree(source,stage)
        if (stage/RECEIPT).exists():
            require(read_json(stage/RECEIPT)==receipt,"archive receipt mismatch")
        else:
            with (stage/RECEIPT).open("x",encoding="utf-8") as f:json.dump(receipt,f,ensure_ascii=False,indent=2)
        inspect_installed(stage,host)
        if dest.exists():os.rename(dest,old)
        try:os.rename(stage,dest)
        except Exception:
            if old.exists():os.rename(old,dest)
            raise
def install(bundle,project,confirm=False,allow_draft=False,update=False):
    require(confirm,"explicit confirmation required")
    source,r=bundle_data(bundle,allow_draft)
    host=r["host"];project,dest=location(project,host)
    if update:
        require(dest.exists(),"install first")
        current=inspect_installed(dest,host)
        require(current["bundle_id"]!=r["bundle_id"],"same bundle")
        require(tuple(map(int,r["version"].split(".")))>=tuple(map(int,current["version"].split("."))),"downgrade requires rollback")
        snapshot(dest,history_dir(project,host),current,host)
    else:require(not dest.exists(),"existing skill; use managed update")
    replace_directory(dest,source,r,host)
    return status(project,host)
def rollback(project,host,bundle_id,confirm=False,allow_draft=False):
    require(confirm,"explicit confirmation required")
    require(bool(re.fullmatch(r"[a-f0-9]{64}",bundle_id)),"bundle id")
    project,dest=location(project,host)
    current=inspect_installed(dest,host)
    archive=history_dir(project,host)
    source=archive/bundle_id
    r=inspect_installed(source,host)
    require(r["bundle_id"]==bundle_id and current["bundle_id"]!=bundle_id,"archive mismatch")
    require(r["application_status"] in {"verified","released"} or (allow_draft and r["application_status"]=="draft"),"draft opt-in required")
    require(all(x.get("status") in {"verified","released"} or (allow_draft and x.get("status")=="draft") for x in r["manifest"]["files"] if "skill" in x),"skill status")
    snapshot(dest,archive,current,host)
    replace_directory(dest,source,r,host)
    return status(project,host)
def main():
    p=argparse.ArgumentParser();sub=p.add_subparsers(dest="command",required=True)
    for name in ("install","update","rollback","status"):
        a=sub.add_parser(name);a.add_argument("--project",required=True,type=Path)
        if name in {"install","update"}:a.add_argument("--bundle",required=True,type=Path)
        else:a.add_argument("--host",required=True,choices=NATIVE)
        if name=="rollback":a.add_argument("--bundle-id",required=True)
        if name!="status":a.add_argument("--confirm",action="store_true");a.add_argument("--allow-draft",action="store_true")
    a=p.parse_args()
    try:
        if a.command=="status":r=status(a.project,a.host)
        elif a.command=="rollback":r=rollback(a.project,a.host,a.bundle_id,a.confirm,a.allow_draft)
        else:r=install(a.bundle,a.project,a.confirm,a.allow_draft,a.command=="update")
        print(json.dumps(r,ensure_ascii=False));return 0
    except Exception as e:
        print(json.dumps({"status":"blocked","error_type":type(e).__name__}));return 2
if __name__=="__main__":raise SystemExit(main())
