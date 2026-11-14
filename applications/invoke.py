"""Host-neutral invocation compiler; local dispatch only, no autonomous model calls."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from launch import ROOT,index,resolve,norm,require,start

MAX_SOURCE=8_000_000
PREFIX=re.compile(r"^(?:调用|使用)\s*|^(?:run|use)\s+",re.I)
def discover(allow_draft=False,root=ROOT):
    apps,_=index(root)
    return [{k:a[k] for k in ("id","display_name","english_name","aliases","version","status","purpose")} for a in apps
            if a["status"] in {"verified","released"} or (allow_draft and a["status"]=="draft")]
def recognize(command,root=ROOT):
    require(isinstance(command,str),"command type")
    command=norm(command)
    require(0<len(command)<=256,"command length")
    command=command.removesuffix(":").strip()
    try:return resolve(command,root)
    except ValueError:pass
    name=PREFIX.sub("",command,count=1)
    require(name!=command and bool(name),"explicit application selection required")
    return resolve(name,root)
def sha(path,limit=MAX_SOURCE):
    p=Path(path);require(p.is_file() and p.stat().st_size<=limit,"missing/oversized artifact")
    return hashlib.sha256(p.read_bytes()).hexdigest()
def compile_plan(command,kind,source,allow_draft=False,candidate=None,root=ROOT):
    app=recognize(command,root)
    require(app["status"] in {"verified","released"} or (allow_draft and app["status"]=="draft"),"application status")
    require(kind in {"text","json","semantic"},"kind")
    require((kind=="semantic")==bool(candidate),"candidate only for semantic")
    assets={name:sha(root/app[name]) for name in ("path","workflow","input_contract","output_contract","profile","entrypoint")}
    assets["registry"]=sha(root/"registry/applications.json")
    assets["invoker"]=sha(root/"applications/invoke.py")
    return {"protocol":"application-invocation-v0.1","application_id":app["id"],"version":app["version"],
            "application_status":app["status"],"draft_opt_in":allow_draft,"kind":kind,"source_sha256":sha(source),
            "candidate_sha256":sha(candidate) if candidate else None,"assets":assets,
            "status":"planned","execution":"not-run","authorization":"confirmation-required","scope":"local-workflow-start-only"}
def dispatch(plan,command,kind,source,out,confirm=False,allow_draft=False,candidate=None,root=ROOT):
    require(confirm,"explicit confirmation required")
    fresh=compile_plan(command,kind,source,allow_draft,candidate,root)
    require(plan==fresh,"plan changed; compile again")
    require(not Path(out).exists(),"output exists")
    return start(fresh["application_id"],kind,source,out,allow_draft,candidate,root)
def read_plan(path):
    def pairs(items):
        d={}
        for k,v in items:
            require(k not in d,"duplicate plan key");d[k]=v
        return d
    require(path.is_file() and path.stat().st_size<=65536,"plan size")
    return json.loads(path.read_text(encoding="utf-8"),object_pairs_hook=pairs)
def main():
    p=argparse.ArgumentParser();sub=p.add_subparsers(dest="cmd",required=True)
    a=sub.add_parser("discover");a.add_argument("--allow-draft",action="store_true")
    for name in ("plan","dispatch"):
        a=sub.add_parser(name);a.add_argument("command");a.add_argument("--kind",required=True,choices=["text","json","semantic"]);a.add_argument("--source",type=Path,required=True);a.add_argument("--candidate",type=Path);a.add_argument("--allow-draft",action="store_true");a.add_argument("--plan",type=Path,required=True)
        if name=="dispatch":a.add_argument("--out",type=Path,required=True);a.add_argument("--confirm",action="store_true")
    args=p.parse_args()
    try:
        if args.cmd=="discover":print(json.dumps(discover(args.allow_draft),ensure_ascii=False,indent=2))
        elif args.cmd=="plan":
            plan=compile_plan(args.command,args.kind,args.source,args.allow_draft,args.candidate)
            with args.plan.open("x",encoding="utf-8") as f:json.dump(plan,f,ensure_ascii=False,indent=2)
            print(json.dumps({"status":"planned","application_id":plan["application_id"],"execution":"not-run"}))
        else:return dispatch(read_plan(args.plan),args.command,args.kind,args.source,args.out,args.confirm,args.allow_draft,args.candidate)
        return 0
    except Exception as exc:
        print(json.dumps({"status":"blocked","error_type":type(exc).__name__}));return 2
if __name__=="__main__":raise SystemExit(main())
