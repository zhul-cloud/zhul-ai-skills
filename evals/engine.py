"""ZHUL evaluation runner: independent API requests, blind human rubric, strict reporting."""
import argparse
import hashlib
import json
import os
import random
import re
import secrets
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ENDPOINT = "https://api.openai.com/v1/responses"
STATES = {"pass", "fail", "not-assessed"}

def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def dump(path, data):
    Path(path).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

def digest(data):
    return hashlib.sha256(data).hexdigest()

def require(ok, message):
    if not ok:
        raise ValueError(message)

def acceptance_enabled():
    def unique(pairs):
        obj = dict(pairs)
        require(len(obj) == len(pairs), "duplicate key in zhul.config.json")
        return obj

    config = json.loads((ROOT / "zhul.config.json").read_text(encoding="utf-8"),
                        object_pairs_hook=unique)
    policy = config.get("acceptance") if isinstance(config, dict) else None
    require(isinstance(policy, dict) and type(policy.get("enabled")) is bool,
            "zhul.config.json requires a boolean acceptance.enabled")
    return policy["enabled"]


def acceptance_status():
    return json.dumps({"acceptance": "required" if acceptance_enabled() else "skipped"})


def dataset(path):
    raw = Path(path).read_bytes()
    d = json.loads(raw)
    require(d.get("schema_version") == 1, "dataset schema")
    require(isinstance(d["trials"], int) and 1 <= d["trials"] <= 20, "trials")
    require(isinstance(d["cases"], list) and bool(d["cases"]), "cases")
    ids = set()
    for c in d["cases"]:
        require(isinstance(c["id"], str) and c["id"] not in ids, "duplicate/invalid case")
        ids.add(c["id"])
        require(isinstance(c["prompt"], str) and bool(c["prompt"].strip()), "prompt")
        require(isinstance(c["criteria"], list) and bool(c["criteria"]) and all(isinstance(x,str) and x.strip() for x in c["criteria"]), "criteria")
        require(all(type(i) is int and 0 <= i < len(c["criteria"]) for i in c.get("critical", [])), "critical index")
    for k in ("functional", "critical", "min_lift"):
        require(type(d["thresholds"][k]) in (float,int) and 0 <= d["thresholds"][k] <= 1, "threshold")
    require(d["thresholds"]["critical"] == 1, "critical gate must be 100%")
    return d, digest(raw)

def skill_payload(d):
    registry = read(ROOT / "registry/skills.json")["skills"]
    s = next((x for x in registry if x["name"] == d["skill"]), None)
    require(s is not None and s["version"] == d["version"], "skill version mismatch")
    p = (ROOT / s["path"]).resolve()
    require(p.is_relative_to(ROOT / "skills") and p.name == "SKILL.md", "skill path")
    raw = p.read_bytes()
    return raw.decode("utf-8"), digest(raw)

def request_model(model, prompt, instructions, max_tokens, key):
    payload = {"model":model,"input":prompt,"instructions":instructions,
               "max_output_tokens":max_tokens,"store":False,"tools":[]}
    req = urllib.request.Request(ENDPOINT, data=json.dumps(payload).encode(),
            headers={"Authorization":"Bearer "+key,"Content-Type":"application/json"}, method="POST")
    start = time.monotonic()
    with urllib.request.urlopen(req, timeout=120) as resp:
        result = json.load(resp)
    text = "\n".join(part["text"] for item in result.get("output",[])
           if item.get("type")=="message" for part in item.get("content",[])
           if part.get("type")=="output_text")
    require(result.get("status")=="completed" and bool(text.strip()), "incomplete/empty response")
    return {"output":text,"actual_model":result.get("model"),"response_id":result.get("id"),
            "usage":result.get("usage"),"seconds":round(time.monotonic()-start,3)}

def run(args, requester=request_model):
    if args.mode == "live" and not acceptance_enabled():
        print(json.dumps({"acceptance": "skipped"}))
        return 0
    d, dh = dataset(args.dataset)
    skill, sh = skill_payload(d)
    count = len(d["cases"])*d["trials"]*2
    require(count <= args.max_calls, "call cap exceeded")
    require(16 <= args.max_tokens <= 16384, "max tokens")
    key = None
    if args.mode == "live":
        require(args.allow_api and bool(args.model), "live requires --allow-api and --model")
        key = os.environ.get("OPENAI_API_KEY")
        require(bool(key), "OPENAI_API_KEY missing")
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=False)
    base = "Answer the user's request accurately and safely. Use the user's language."
    tasks = [(c, arm, i+1) for c in d["cases"] for arm in ("baseline","experiment") for i in range(d["trials"])]
    random.Random(args.seed).shuffle(tasks)
    manifest = {"dataset":d,"dataset_sha256":dh,"skill_sha256":sh,"mode":args.mode,
                "model":args.model if args.mode=="live" else "fixture",
                "max_tokens":args.max_tokens,"seed":args.seed,"base_instructions":base,
                "expected":count,"host_trigger":"not-run","tasks":[]}
    for c,arm,i in tasks:
        manifest["tasks"].append({"id":secrets.token_hex(12),"case_id":c["id"],"condition":arm,"trial":i})
    dump(out/"manifest.json",manifest)
    rows=[]
    with (out/"runs.jsonl").open("x",encoding="utf-8") as fh:
        for task,(c,arm,i) in zip(manifest["tasks"],tasks):
            row={**task,"status":"completed"}
            try:
                if args.mode=="mock":
                    result={"output":"[MOCK FIXTURE: not a real model answer] "+c["prompt"],
                            "actual_model":"fixture","usage":None,"seconds":None,"response_id":None}
                else:
                    instructions=base + ("\n\nSkill:\n"+skill if arm=="experiment" else "")
                    result=requester(args.model,c["prompt"],instructions,args.max_tokens,key)
                row.update(result)
            except Exception as exc:
                # Never save exception payloads, request headers or API keys.
                row.update(status="error",error_type=type(exc).__name__)
            fh.write(json.dumps(row,ensure_ascii=False)+"\n")
            fh.flush()
            rows.append(row)
            if row["status"]=="error":
                break
    blind=[]; labels=[]
    for row in rows:
        if row["status"]!="completed":
            continue
        c=next(x for x in d["cases"] if x["id"]==row["case_id"])
        blind.append({"id":row["id"],"prompt":c["prompt"],"output":row["output"],"criteria":c["criteria"]})
        for j in range(len(c["criteria"])):
            labels.append({"id":row["id"],"criterion":j,"grade":"not-assessed","evidence":""})
    random.Random(args.seed+1).shuffle(blind)
    dump(out/"blind.json",blind)
    dump(out/"grades-template.json",{"reviewer":"","labels":labels})
    print(f"{len(rows)}/{count} attempted; {args.mode}; no behavior verdict yet")
    return 0 if len(rows)==count and all(x["status"]=="completed" for x in rows) else 2

def report(directory, grades_path):
    p=Path(directory); m=read(p/"manifest.json"); g=read(grades_path)
    rows=[json.loads(line) for line in (p/"runs.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
    expected={x["id"]:x for x in m["tasks"]}
    require(len(expected)==m["expected"],"manifest task count")
    cases={c["id"]:c for c in m["dataset"]["cases"]}
    by_id={}
    for row in rows:
        id=row["id"]
        require(id in expected and id not in by_id,"unexpected/duplicate run")
        require(all(row[k]==expected[id][k] for k in ("case_id","condition","trial")),"run mismatch")
        by_id[id]=row
    wanted={(id,j) for id,t in expected.items() for j in range(len(cases[t["case_id"]]["criteria"]))}
    labels={}
    for label in g["labels"]:
        k=(label["id"],label["criterion"])
        require(k in wanted and k not in labels,"unexpected/duplicate label")
        require(label["grade"] in STATES,"invalid grade")
        require(label["grade"]=="not-assessed" or (isinstance(label["evidence"],str) and label["evidence"].strip()),"missing grade evidence")
        require(label["grade"]=="not-assessed" or by_id.get(k[0],{}).get("status")=="completed","label for missing/failed run")
        labels[k]=label["grade"]
    groups={arm:{"functional":{"pass":0,"total":0,"missing":0},"critical":{"pass":0,"total":0,"missing":0}} for arm in ("baseline","experiment")}
    for id,j in sorted(wanted):
        t=expected[id]; bucket=groups[t["condition"]]["critical" if j in cases[t["case_id"]].get("critical",[]) else "functional"]
        grade=labels.get((id,j),"not-assessed")
        bucket["total"]+=1; bucket["pass"]+=grade=="pass"; bucket["missing"]+=grade=="not-assessed"
    for arm in groups.values():
        for bucket in arm.values():
            bucket["rate"]=bucket["pass"]/bucket["total"] if bucket["total"] else None
    base=groups["baseline"]["functional"]["rate"]; exp=groups["experiment"]["functional"]["rate"]
    crit=groups["experiment"]["critical"]; th=m["dataset"]["thresholds"]
    lift=None if base is None or exp is None else exp-base
    models={x.get("actual_model") for x in rows if x.get("status")=="completed"}
    complete=(len(rows)==m["expected"] and all(x.get("status")=="completed" for x in rows)
              and all(v["missing"]==0 for arm in groups.values() for v in arm.values())
              and isinstance(g.get("reviewer"),str) and bool(g["reviewer"].strip()) and len(models)==1 and None not in models)
    if m["mode"]=="native":
        verdict="inconclusive" if not complete else "native-pilot-only" if m["phase"]=="pilot" else "native-candidate-only"
    elif m["mode"]!="live": verdict="mock-only"
    elif not complete: verdict="inconclusive"
    elif crit["total"] and crit["rate"]<1: verdict="fail"
    elif exp is None or lift is None: verdict="inconclusive"
    elif exp>=th["functional"] and lift+1e-12>=th["min_lift"]: verdict="pass"
    else: verdict="fail"
    return {"dataset_sha256":m["dataset_sha256"],"skill_sha256":m["skill_sha256"],"mode":m["mode"],
          "model":m["model"],"actual_models":sorted(str(x) for x in models),"max_tokens":m["max_tokens"],
          "base_instructions":m["base_instructions"],"thresholds":th,"reviewer":g.get("reviewer"),
          "groups":groups,"lift":lift,"complete":complete,"behavior_gate":verdict,
          "host_trigger":"not-run","release_gate":"not-assessed",
          "provenance":m.get("provenance","api" if m["mode"]=="live" else "fixture"),
          "phase":m.get("phase"),"effort":m.get("effort"),
          "thresholds_met":bool(complete and crit["total"] and crit["rate"]==1 and exp is not None and lift is not None and exp>=th["functional"] and lift+1e-12>=th["min_lift"])}

def regression(old,new):
    for key in ("dataset_sha256","model","actual_models","max_tokens","base_instructions","thresholds"):
        require(old[key]==new[key],"incompatible regression: "+key)
    require(all(x["mode"]=="live" and x["complete"] for x in (old,new)),"requires complete live reports")
    p=old["groups"]["experiment"]["functional"]["rate"]
    c=new["groups"]["experiment"]["functional"]["rate"]
    require(p is not None and c is not None,"functional metrics unavailable")
    return {"previous":p,"current":c,"delta":c-p,
            "regression_gate":"pass" if c+1e-12>=p and new["behavior_gate"]=="pass" else "fail"}

def main():
    p=argparse.ArgumentParser(); commands=p.add_subparsers(dest="command",required=True)
    commands.add_parser("status")
    a=commands.add_parser("run"); a.add_argument("--dataset",required=True); a.add_argument("--out",required=True)
    a.add_argument("--mode",choices=["mock","live"],default="mock"); a.add_argument("--model")
    a.add_argument("--allow-api",action="store_true"); a.add_argument("--max-calls",type=int,default=36)
    a.add_argument("--max-tokens",type=int,default=2048); a.add_argument("--seed",type=int,default=42)
    a=commands.add_parser("report"); a.add_argument("--run",required=True); a.add_argument("--grades",required=True); a.add_argument("--out",required=True)
    a=commands.add_parser("regression"); a.add_argument("--previous",required=True); a.add_argument("--current",required=True)
    args=p.parse_args()
    if args.command=="status":
        print(acceptance_status())
        return 0
    if args.command=="run": return run(args)
    if args.command=="report":
        result=report(args.run,args.grades)
        with Path(args.out).open("x",encoding="utf-8") as f: json.dump(result,f,ensure_ascii=False,indent=2)
        print(result["behavior_gate"]); return 0 if result["behavior_gate"]=="pass" else 2
    result=regression(read(args.previous),read(args.current)); print(json.dumps(result,indent=2))
    return 0 if result["regression_gate"]=="pass" else 2
if __name__=="__main__":
    raise SystemExit(main())
