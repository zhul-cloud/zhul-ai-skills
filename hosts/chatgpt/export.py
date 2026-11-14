"""Manual ChatGPT Project package export; never installs or invokes host."""
import argparse
import hashlib
import json
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"applications"))
from launch import resolve,require

ASSETS={
 "application.md":"applications/customer-due-diligence/README.md",
 "customer-research.md":"skills/domain/customer-research/SKILL.md",
 "customer-qualification.md":"skills/domain/customer-qualification/SKILL.md",
 "input-spec.md":"inputs/customer-due-diligence/input-spec.md",
 "input-schema.json":"inputs/customer-due-diligence/input-schema.json",
 "output-spec.md":"outputs/customer-due-diligence/output-spec.md",
 "output-schema.json":"outputs/customer-due-diligence/output-schema.json",
 "field-catalog.json":"outputs/customer-due-diligence/field-catalog.json",
 "report-template.md":"outputs/customer-due-diligence/templates/report.md",
 "enterprise-profile.json":"profiles/enterprise/fouwell/customer-research-v0.1.json",
}
INSTRUCTIONS="hosts/chatgpt/project-instructions.txt"
def digest(raw):return hashlib.sha256(raw).hexdigest()
def export(app_name,out,allow_draft=False,root=ROOT):
    app=resolve(app_name,root)
    require(app["id"]=="customer-due-diligence","unsupported application")
    require(app["status"] in {"verified","released"} or (allow_draft and app["status"]=="draft"),"draft opt-in required")
    require(app["version"]=="0.1.0","adapter instructions version mismatch")
    records=[]
    payload={}
    registry=json.loads((root/"registry/skills.json").read_text(encoding="utf-8"))
    skills={s["path"]:s for s in registry["skills"]}
    for name,src in {**ASSETS,"project-instructions.txt":INSTRUCTIONS}.items():
        path=(root/src).resolve()
        require(path.is_relative_to(root.resolve()) and path.is_file(),"asset missing")
        raw=path.read_bytes()
        require(len(raw)<=1_000_000,"asset size")
        row={"file":name,"source":src,"sha256":digest(raw),"role":"instructions" if src==INSTRUCTIONS else "reference"}
        if src.startswith("skills/"):
            skill=skills[src]
            require(skill["status"]=="verified" or (allow_draft and skill["status"]=="draft"),"skill status")
            row.update(skill=skill["name"],version=skill["version"],status=skill["status"])
        records.append(row);payload[name]=raw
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
