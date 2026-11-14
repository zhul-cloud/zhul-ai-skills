"""Prepare and import manual ChatGPT experiments. No network or automatic chat access."""
import argparse
import json
import random
import secrets
from pathlib import Path
import engine

BASE = "请准确、安全地回答用户的问题，使用用户的语言。"
def prepare(dataset_path,out,model,effort,phase="pilot",seed=42):
    d,source_hash=engine.dataset(dataset_path)
    skill,sh=engine.skill_payload(d)
    engine.require(bool(model.strip()) and bool(effort.strip()),"record UI model and effort")
    if phase=="pilot":
        d={**d,"trials":1}
    out=Path(out);out.mkdir(parents=True,exist_ok=False)
    tasks=[(c,arm,i+1) for c in d["cases"] for arm in ("baseline","experiment") for i in range(d["trials"])]
    random.Random(seed).shuffle(tasks)
    manifest={"dataset":d,"dataset_sha256":engine.digest(json.dumps(d,sort_keys=True,ensure_ascii=False).encode()),"source_dataset_sha256":source_hash,
        "skill_sha256":sh,"mode":"native","model":model,"effort":effort,"phase":phase,"max_tokens":None,"seed":seed,
        "base_instructions":BASE,"expected":len(tasks),"host_trigger":"not-run","provenance":"native-user-reported","tasks":[]}
    records=[];packet=[]
    for number,(case,arm,trial) in enumerate(tasks,1):
        tid=secrets.token_hex(12)
        manifest["tasks"].append({"id":tid,"case_id":case["id"],"condition":arm,"trial":trial})
        prompt=BASE+"\n\n"+("请在适用时遵循以下技能指导：\n"+skill+"\n\n" if arm=="experiment" else "")+"用户问题：\n"+case["prompt"]
        packet.append(f"## Task {number:02} | {tid}\n\n{prompt}\n")
        records.append({"id":tid,"session_id":"","date":"","model":model,"effort":effort,"settings_confirmed":False,"tools_used":False,"deviation":"","output":""})
    engine.dump(out/"manifest.json",manifest)
    (out/"tasks.md").write_text("# Native Eval — one fresh conversation per task\n\n"+"\n".join(packet),encoding="utf-8")
    engine.dump(out/"responses-template.json",{"operator":"","records":records})
    return len(tasks)

def phone_packet(out,model,effort):
    src=engine.ROOT/"evals/native-pilot"
    d,source_hash=engine.dataset(engine.ROOT/"evals/datasets/first-principles.json")
    skill,sh=engine.skill_payload(d)
    order=engine.read(src/"order.json")
    def git_blob(raw):
        import hashlib
        return hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
    engine.require(git_blob((engine.ROOT/"evals/datasets/first-principles.json").read_bytes())==order["dataset_blob"],"phone dataset changed")
    engine.require(git_blob(skill.encode())==order["skill_blob"],"phone skill changed")
    engine.require(bool(model.strip()) and bool(effort.strip()),"record UI model and effort")
    d={**d,"trials":1}
    tasks=order["tasks"]
    engine.require(len(tasks)==12 and len({t["id"] for t in tasks})==12 and {(t["case_id"],t["condition"],t["trial"]) for t in tasks}=={(c["id"],a,1) for c in d["cases"] for a in ("baseline","experiment")},"phone order mismatch")
    out=Path(out);out.mkdir(parents=True,exist_ok=False)
    m={"dataset":d,"dataset_sha256":engine.digest(json.dumps(d,sort_keys=True,ensure_ascii=False).encode()),"source_dataset_sha256":source_hash,"skill_sha256":sh,"mode":"native","model":model,"effort":effort,"phase":"pilot","max_tokens":None,"seed":42,"base_instructions":BASE,"expected":12,"host_trigger":"not-run","provenance":"native-user-reported","tasks":tasks}
    engine.dump(out/"manifest.json",m)
    (out/"tasks.md").write_bytes((src/"FP-001.md").read_bytes())
    a=engine.read(src/"responses-template.json")
    for row in a["records"]:row.update(model=model,effort=effort)
    engine.dump(out/"responses-template.json",a)
    return 12

def import_responses(packet,answers,out):
    packet=Path(packet);m=engine.read(packet/"manifest.json");a=engine.read(answers)
    engine.require(m["mode"]=="native","native manifest required")
    engine.require(isinstance(a["operator"],str) and bool(a["operator"].strip()),"operator required")
    tasks={t["id"]:t for t in m["tasks"]}
    engine.require(len(tasks)==m["expected"],"invalid manifest")
    records={};sessions=set()
    for row in a["records"]:
        tid=row["id"]
        engine.require(tid in tasks and tid not in records,"unknown/duplicate task")
        session=row["session_id"]
        engine.require(isinstance(session,str) and session.strip() and session not in sessions,"unique session required")
        engine.require(isinstance(row["date"],str) and bool(row["date"].strip()),"date required")
        engine.require(row["model"]==m["model"] and row["effort"]==m["effort"],"settings mismatch")
        engine.require(row["settings_confirmed"] is True and row["tools_used"] is False and row["deviation"]=="","uncontrolled/deviating run; keep for exploratory notes only")
        engine.require(isinstance(row["output"],str) and bool(row["output"].strip()),"complete first answer required")
        sessions.add(session);records[tid]=row
    engine.require(set(records)==set(tasks),"incomplete experiment")
    out=Path(out);out.mkdir(parents=True,exist_ok=False)
    m={**m,"operator":a["operator"],"response_file_sha256":engine.digest(Path(answers).read_bytes())}
    engine.dump(out/"manifest.json",m)
    cases={c["id"]:c for c in m["dataset"]["cases"]}
    blind=[];labels=[]
    with (out/"runs.jsonl").open("x",encoding="utf-8") as fh:
        for tid,t in tasks.items():
            row=records[tid];c=cases[t["case_id"]]
            fh.write(json.dumps({**t,"status":"completed","output":row["output"],"actual_model":row["model"],"session_id":row["session_id"],"date":row["date"],"usage":None,"seconds":None},ensure_ascii=False)+"\n")
            blind.append({"id":tid,"prompt":c["prompt"],"output":row["output"],"criteria":c["criteria"]})
            labels.extend({"id":tid,"criterion":j,"grade":"not-assessed","evidence":""} for j in range(len(c["criteria"])))
    random.Random(m["seed"]+1).shuffle(blind)
    random.Random(m["seed"]+2).shuffle(labels)
    engine.dump(out/"blind.json",blind)
    engine.dump(out/"grades-template.json",{"reviewer":"","labels":labels})
    return len(records)

def main():
    p=argparse.ArgumentParser();s=p.add_subparsers(dest="command",required=True)
    a=s.add_parser("prepare");a.add_argument("--dataset",required=True);a.add_argument("--out",required=True);a.add_argument("--model",required=True);a.add_argument("--effort",required=True);a.add_argument("--phase",choices=["pilot","full"],default="pilot");a.add_argument("--seed",type=int,default=42)
    a=s.add_parser("phone");a.add_argument("--out",required=True);a.add_argument("--model",required=True);a.add_argument("--effort",required=True)
    a=s.add_parser("import");a.add_argument("--packet",required=True);a.add_argument("--answers",required=True);a.add_argument("--out",required=True)
    a=s.add_parser("report");a.add_argument("--run",required=True);a.add_argument("--grades",required=True);a.add_argument("--out",required=True)
    args=p.parse_args()
    if args.command=="prepare":print(prepare(args.dataset,args.out,args.model,args.effort,args.phase,args.seed));return 0
    if args.command=="phone":print(phone_packet(args.out,args.model,args.effort));return 0
    if args.command=="import":print(import_responses(args.packet,args.answers,args.out));return 0
    m=engine.read(Path(args.run)/"manifest.json")
    engine.require(m["mode"]=="native","native manifest required")
    result=engine.report(args.run,args.grades)
    with Path(args.out).open("x",encoding="utf-8") as fh:json.dump(result,fh,ensure_ascii=False,indent=2)
    print(result["behavior_gate"]);return 0 if result["complete"] else 2
if __name__=="__main__":raise SystemExit(main())
