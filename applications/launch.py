"""Exact application-name resolver and local workflow launcher; no natural language classifier."""
import argparse
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
KEYS={"id","display_name","english_name","aliases","version","status","purpose","path","workflow","input_contract","output_contract","profile","entrypoint"}
def require(ok,msg):
    if not ok:raise ValueError(msg)
def norm(value):
    require(isinstance(value,str),"name type")
    return " ".join(unicodedata.normalize("NFKC",value).casefold().split())
def index(root=ROOT):
    reg=json.loads((root/"registry/applications.json").read_text(encoding="utf-8"))
    require(reg["schema_version"]==1 and isinstance(reg["applications"],list),"registry")
    result={}
    for app in reg["applications"]:
        require(set(app)==KEYS,"application fields")
        aid=app["id"]
        require(isinstance(aid,str) and bool(re.fullmatch(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*",aid)),"id")
        require(bool(re.fullmatch(r"\d+\.\d+\.\d+",app["version"])),"version")
        require(app["status"] in {"draft","verified","released","deprecated"},"status")
        require(app["display_name"].startswith("烛龙") and len(app["display_name"])>2,"Chinese brand")
        require(app["english_name"].startswith("ZHUL ") and len(app["english_name"])>5,"English brand")
        require(isinstance(app["aliases"],list) and bool(app["aliases"]),"aliases")
        require(isinstance(app["purpose"],str) and bool(app["purpose"].strip()),"purpose")
        expected={"path":f"applications/{aid}/README.md","workflow":f"workflows/{aid}/engine.py","input_contract":f"inputs/{aid}/input-schema.json","output_contract":f"outputs/{aid}/output-schema.json","entrypoint":"applications/launch.py"}
        for name,path in expected.items():
            require(app[name]==path,"unexpected application path")
        for name in (*expected,"profile"):
            path=(root/app[name]).resolve()
            require(path.is_relative_to(root.resolve()) and path.is_file(),"missing or unsafe path")
        require((root/app["profile"]).resolve().is_relative_to((root/"profiles").resolve()),"profile path")
        for name in [aid,app["display_name"],app["english_name"],*app["aliases"]]:
            key=norm(name)
            require(key and key not in result and key not in {"分析","帮我","助手","ai","help"},"duplicate or broad name")
            result[key]=app
    return reg["applications"],result

def resolve(name,root=ROOT):
    _,names=index(root)
    app=names.get(norm(name))
    require(app is not None,"unknown application")
    return app

def start(name,kind,source,out,allow_draft=False,candidate=None,root=ROOT):
    app=resolve(name,root)
    require(app["status"] in {"verified","released"} or (app["status"]=="draft" and allow_draft),"application not eligible")
    require(kind in {"text","json","semantic"},"kind")
    require((kind=="semantic")==bool(candidate),"candidate required only for semantic")
    cmd=[sys.executable,str(root/app["workflow"]),"start","--kind",kind,"--source",str(source),"--out",str(out)]
    if allow_draft:cmd.append("--allow-draft")
    if candidate:cmd.extend(["--candidate",str(candidate)])
    # No shell, no model calls. Workflow enforces its own gates.
    return subprocess.run(cmd,check=False).returncode

def main():
    p=argparse.ArgumentParser()
    sub=p.add_subparsers(dest="cmd",required=True)
    sub.add_parser("list")
    a=sub.add_parser("resolve");a.add_argument("name")
    a=sub.add_parser("start");a.add_argument("name");a.add_argument("--kind",choices=["text","json","semantic"],required=True);a.add_argument("--source",type=Path,required=True);a.add_argument("--candidate",type=Path);a.add_argument("--out",type=Path,required=True);a.add_argument("--allow-draft",action="store_true")
    args=p.parse_args()
    try:
        if args.cmd=="list":
            apps,_=index()
            print(json.dumps(apps,ensure_ascii=False,indent=2))
        elif args.cmd=="resolve":
            print(json.dumps(resolve(args.name),ensure_ascii=False,indent=2))
        else:return start(args.name,args.kind,args.source,args.out,args.allow_draft,args.candidate)
        return 0
    except Exception as e:
        print(json.dumps({"status":"blocked","error_type":type(e).__name__}))
        return 2
if __name__=="__main__":raise SystemExit(main())
