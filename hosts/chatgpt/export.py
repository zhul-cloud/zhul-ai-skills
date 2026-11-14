"""Manual ChatGPT Project package export; never installs or invokes host."""
import argparse
import hashlib
import json
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"applications"))
from launch import resolve,require

sys.path.insert(0,str(ROOT/"hosts"))
from universal import ASSETS,INSTRUCTIONS,collect
def digest(raw):return hashlib.sha256(raw).hexdigest()
def export(app_name,out,allow_draft=False,root=ROOT):
    app,payload,records=collect(app_name,allow_draft,root)
    manifest={"protocol":"chatgpt-host-v0.1","application_id":app["id"],"application_version":app["version"],"application_status":app["status"],"installation":"not-run","host_validation":"not-run","mode":"manual-project","files":records}
    out=Path(out).resolve();out.mkdir(mode=0o700,exist_ok=False)
    for name,raw in payload.items():
        with (out/name).open("xb") as f:f.write(raw)
    with (out/"manifest.json").open("x",encoding="utf-8") as f:json.dump(manifest,f,ensure_ascii=False,indent=2)
    return manifest
def main():
    p=argparse.ArgumentParser();p.add_argument("--app",required=True);p.add_argument("--out",required=True,type=Path);p.add_argument("--allow-draft",action="store_true");a=p.parse_args()
    try:
        manifest=export(a.app,a.out,a.allow_draft)
        print(json.dumps({"status":"exported","files":len(manifest["files"]),"installation":"not-run"}))
        return 0
    except Exception as exc:
        print(json.dumps({"status":"blocked","error_type":type(exc).__name__}));return 2
if __name__=="__main__":raise SystemExit(main())
