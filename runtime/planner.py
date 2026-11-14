"""Deterministic reference plan compiler; never executes skills."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
ROUTES={"direct":None,"diagnose":"socratic-questioning","redesign":"first-principles","diagnose-and-redesign":"thinking-decision","verify-claim":"critical-thinking","analyze-system":"systems-thinking","investigate-cause":"root-cause-analysis","choose-option":"decision-making","analyze-contradictions":"contradiction-analysis","gather-evidence":"investigation-research","test-in-practice":"practice-driven-thinking","plan-strategy":"strategic-thinking","focus-resources":"resource-concentration","correct-judgment":"self-correction", "plan-from-investigation":"mao-methodology","implement-and-review":"strategy-practice"}
COMPOSITION_INTENTS={"diagnose-and-redesign","plan-from-investigation","implement-and-review"}
def read(path):
    return json.loads(path.read_text(encoding="utf-8"))
def require(ok, message):
    if not ok: raise ValueError(message)

def compile_plan(intent,allow_draft=False,root=ROOT):
    require(intent in ROUTES,"unsupported intent")
    plan={"schema_version":1,"intent":intent,"status":"planned","execution":"not-run","steps":[],"max_steps":3,"stop_on":["needs-input","blocked","goal-achieved","budget-exhausted"],"draft_opt_in":allow_draft}
    if intent=="direct":return plan
    registry=read(root/"registry/skills.json")
    require(registry["schema_version"]==1,"registry schema")
    skills={s["name"]:s for s in registry["skills"]}
    require(len(skills)==len(registry["skills"]),"duplicate skill")
    if intent in COMPOSITION_INTENTS:
        reg=read(root/"registry/compositions.json")
        require(reg["schema_version"]==1,"composition schema")
        compositions={c["name"]:c for c in reg["compositions"]}
        require(len(compositions)==len(reg["compositions"]),"duplicate composition")
        comp=compositions.get(ROUTES[intent])
        require(comp is not None,"composition missing")
        require(comp["status"]=="verified" or (allow_draft and comp["status"]=="draft"),"composition not verified")
        steps=comp["steps"]
        plan["composition"]={"name":comp["name"],"version":comp["version"],"status":comp["status"]}
    else:
        s=skills.get(ROUTES[intent]);require(s is not None,"skill missing")
        steps=[{"skill":s["name"],"version":s["version"],"purpose":intent}]
    require(0<len(steps)<=plan["max_steps"],"step budget exceeded")
    require(len({x["skill"] for x in steps})==len(steps),"repeated skill")
    for i,step in enumerate(steps,1):
        s=skills.get(step["skill"])
        require(s is not None and s["version"]==step["version"],"skill missing/version mismatch")
        require(s["layer"]=="core","reference supports Core only")
        require(s["status"]=="verified" or (allow_draft and s["status"]=="draft"),"skill not verified")
        require(s["dependencies"]==[],"runtime dependencies unsupported")
        path=(root/s["path"]).resolve()
        require(path.is_relative_to((root/"skills/core").resolve()) and path.name=="SKILL.md" and path.parent.name==s["name"],"invalid skill path")
        raw=path.read_bytes()
        require(bool(raw.strip()),"empty skill")
        plan["steps"].append({"index":i,"skill":s["name"],"version":s["version"],"status":s["status"],"path":s["path"],"sha256":hashlib.sha256(raw).hexdigest(),"purpose":step["purpose"]})
    return plan

def main():
    p=argparse.ArgumentParser();p.add_argument("--intent",choices=ROUTES,required=True);p.add_argument("--allow-draft",action="store_true")
    a=p.parse_args()
    try: result=compile_plan(a.intent,a.allow_draft)
    except (ValueError,KeyError,OSError) as exc:
        print(json.dumps({"status":"blocked","reason":str(exc),"execution":"not-run"},ensure_ascii=False));return 2
    print(json.dumps(result,ensure_ascii=False,indent=2));return 0
if __name__=="__main__":raise SystemExit(main())
