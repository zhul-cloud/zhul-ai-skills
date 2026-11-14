"""Local single-operator workflow. External model/research handoff is manual."""
import argparse
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
INPUT=ROOT/"inputs/customer-due-diligence"
OUTPUT=ROOT/"outputs/customer-due-diligence"
MAX_FILE=4_000_000
def require(ok,msg):
    if not ok:raise ValueError(msg)
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def read(path):
    require(path.is_file() and path.stat().st_size<=MAX_FILE,"missing/oversized JSON")
    def pairs(items):
        d={}
        for k,v in items:
            require(k not in d,"duplicate key");d[k]=v
        return d
    def constant(value):raise ValueError("nonfinite")
    return json.loads(path.read_text(encoding="utf-8"),object_pairs_hook=pairs,parse_constant=constant)
def write(path,data):
    with path.open("x",encoding="utf-8") as f:json.dump(data,f,ensure_ascii=False,indent=2)
def invoke(code,*args):
    # Isolated interpreters avoid conflicting input/output validate.py names.
    return subprocess.run([sys.executable,"-c",code,*map(str,args)],capture_output=True,text=True,timeout=120,check=True)
def save_state(run,state,new=False):
    if new:write(run/"state.json",state);return
    temp=run/".state-next.json"
    write(temp,state);os.replace(temp,run/"state.json")
def artifact(run,name):
    path=run/name
    require(path.resolve().is_relative_to(run.resolve()) and path.is_file(),"artifact missing/outside run")
    return path
def load(run,expected):
    state=read(run/"state.json")
    require(state["stage"]==expected,"invalid stage")
    for name,digest in state["artifacts"].items():
        require(sha(artifact(run,name))==digest,"artifact changed")
    return state
def bind(run,state,*names):
    for name in names:state["artifacts"][name]=sha(artifact(run,name))
def start(kind,source,out,allow_draft=False,semantic_candidate=None):
    require(allow_draft,"draft opt-in required")
    require(kind in {"text","json","semantic"},"kind")
    require((kind=="semantic")==bool(semantic_candidate),"semantic candidate required only for semantic")
    out=Path(out).resolve();out.mkdir(mode=0o700,exist_ok=False)
    code="""
import sys
from pathlib import Path
sys.path.insert(0,sys.argv[1])
from adapter import adapt_text,adapt_json,save_bundle
from semantic import bounded,import_candidate
from adapter import unique_json,MAX_TEXT,MAX_JSON
from normalize import write_new
kind,src,out,candidate=sys.argv[2:]
src=Path(src);out=Path(out)
text=bounded(src,MAX_JSON if kind=='json' else MAX_TEXT)
if kind=='semantic':
    d,r,e=import_candidate(text,unique_json(bounded(Path(candidate),MAX_JSON)))
else:
    d,r=adapt_json(text) if kind=='json' else adapt_text(text)
save_bundle(out,d,r)
if kind=='semantic':write_new(out/'extraction-evidence.json',{'fields':e,'source_sha256':r['source_sha256']})
"""
    invoke(code,INPUT,kind,source,out/"intake",semantic_candidate or "")
    state={"workflow":"customer-due-diligence","version":"0.1.0","stage":"needs-input-review","draft_opt_in":True,"artifacts":{},"execution":"manual-not-verified"}
    bind(out,state,"intake/input.json","intake/adapter-review.json")
    if kind=="semantic":bind(out,state,"intake/extraction-evidence.json")
    save_state(out,state,True)
    return state
def approve_input(run,reviewer,confirm=False):
    require(confirm and bool(reviewer.strip()),"explicit operator review required")
    state=load(run,"needs-input-review")
    data=read(run/"intake/input.json")
    review=read(run/"intake/adapter-review.json")
    require(review["input_sha256"]==state["artifacts"]["intake/input.json"],"input digest mismatch")
    plan=json.loads(invoke("import sys,json;sys.path.insert(0,sys.argv[1]);from validate import route;print(json.dumps(route(json.load(open(sys.argv[2],encoding='utf-8')))))",INPUT,run/"intake/input.json").stdout)
    require(plan["status"]=="planned" and plan["skills"],"insufficient/conflicting input")
    require({"markdown","pdf"}<=set(data["execution_options"]["output_formats"]),"legacy requires both formats")
    registry={s["name"]:s for s in read(ROOT/"registry/skills.json")["skills"]}
    steps=[]
    for name in plan["skills"]:
        s=registry[name]
        path=(ROOT/s["path"]).resolve()
        require(s["layer"]=="domain" and s["status"] in {"draft","verified"} and not s["dependencies"] and path.is_relative_to(ROOT/"skills/domain") and path.parent.name==name and path.name=="SKILL.md","unsupported skill")
        raw=path.read_bytes()
        steps.append({"skill":name,"version":s["version"],"status":s["status"],"sha256":hashlib.sha256(raw).hexdigest(),"instructions":raw.decode("utf-8")})
    packet={"workflow":state["workflow"],"version":state["version"],"route":plan["mode"],"input_sha256":state["artifacts"]["intake/input.json"],"input":data,
        "steps":steps,"output_schema":read(OUTPUT/"output-schema.json"),"output_schema_sha256":sha(OUTPUT/"output-schema.json"),
        "output_spec":(OUTPUT/"output-spec.md").read_text(encoding="utf-8"),"output_spec_sha256":sha(OUTPUT/"output-spec.md"),
        "operator":reviewer,"input_review":"operator-attested","policy_status":"proposed-not-approved",
        "scope":"provided-only; any public research separately authorized by host","execution":"not-run"}
    write(run/"handoff.json",packet);bind(run,state,"handoff.json")
    state.update(stage="awaiting-report",route=plan["mode"]);save_state(run,state);return state
def import_report(run,report_path,confirm=False):
    require(confirm,"confirm report belongs to this handoff")
    state=load(run,"awaiting-report");packet=read(run/"handoff.json");report=read(Path(report_path))
    require(sha(OUTPUT/"output-schema.json")==packet["output_schema_sha256"] and sha(OUTPUT/"output-spec.md")==packet["output_spec_sha256"],"contract changed")
    require(report["route"]==state["route"],"report route mismatch")
    require(report["policy_status"]=="proposed-not-approved" and report["policy_approval"] is None,"unapproved policy")
    require(all(c["total"] is None and all(d["score"] is None for d in c["dimensions"].values()) for c in report["scores"].values()),"scores blocked")
    require(report["pdf"]["status"] in {"pending","blocked"},"preexisting delivery claim")
    company=packet["input"]["customer"]["company_name"]["value"]
    if company is not None and state["route"]!="inquiry_only":
        require(report["fields"]["basic"]["company"]["value"]==company,"company mismatch")
    # Validate external bytes before storing the exact parsed object.
    invoke("import sys,json;sys.path.insert(0,sys.argv[1]);from render import validate_report;validate_report(json.load(open(sys.argv[2],encoding='utf-8')))",OUTPUT,Path(report_path))
    write(run/"report.json",report);bind(run,state,"report.json")
    state["stage"]="report-validated";save_state(run,state);return state
def render(run,font=None):
    state=load(run,"report-validated")
    packet=read(run/"handoff.json")
    require(sha(OUTPUT/"output-schema.json")==packet["output_schema_sha256"] and sha(OUTPUT/"output-spec.md")==packet["output_spec_sha256"],"contract changed")
    code="import sys,json;from pathlib import Path;sys.path.insert(0,sys.argv[1]);from render import deliver;print(json.dumps(deliver(json.load(open(sys.argv[2],encoding='utf-8')),Path(sys.argv[3]),Path(sys.argv[4]) if sys.argv[4] else None)))"
    result=json.loads(invoke(code,OUTPUT,run/"report.json",run/"delivery",font or "").stdout)
    names=["delivery/delivery.json"]
    for key in ("markdown","pdf"):
        if result.get(key):
            require(Path(result[key]).name==result[key],"invalid output name")
            names.append("delivery/"+result[key])
    bind(run,state,*names)
    state["stage"]=result["status"] if result["status"]=="rendered-unreviewed" else "render-blocked"
    save_state(run,state);return state
def review_report(run,reviewer,confirm=False):
    require(confirm and bool(reviewer.strip()),"explicit visual/content review required")
    state=load(run,"rendered-unreviewed")
    result=read(run/"delivery/delivery.json")
    require(result["status"]=="rendered-unreviewed" and result["pdf"] and result["markdown"],"render not ready")
    require(state["artifacts"]["delivery/"+result["pdf"]]==result["pdf_sha256"],"PDF digest mismatch")
    receipt={"reviewer":reviewer,"review":"operator-attested-all-pages-and-content","pdf_sha256":result["pdf_sha256"],"markdown_sha256":state["artifacts"]["delivery/"+result["markdown"]],"report_sha256":state["artifacts"]["report.json"],"execution":"manual-not-verified","release":"not-assessed"}
    write(run/"review.json",receipt);bind(run,state,"review.json")
    state["stage"]="reviewed";save_state(run,state);return state
def main():
    p=argparse.ArgumentParser();sub=p.add_subparsers(dest="cmd",required=True)
    a=sub.add_parser("start");a.add_argument("--kind",choices=["text","json","semantic"],required=True);a.add_argument("--source",type=Path,required=True);a.add_argument("--candidate",type=Path);a.add_argument("--out",type=Path,required=True);a.add_argument("--allow-draft",action="store_true")
    for name in ("approve-input","import-report","render","review-report"):
        a=sub.add_parser(name);a.add_argument("--run",type=Path,required=True)
        if name in {"approve-input","review-report"}:a.add_argument("--reviewer",required=True);a.add_argument("--confirm",action="store_true")
        if name=="import-report":a.add_argument("--report",type=Path,required=True);a.add_argument("--confirm",action="store_true")
        if name=="render":a.add_argument("--font",type=Path)
    a=p.parse_args()
    try:
        if a.cmd=="start":s=start(a.kind,a.source,a.out,a.allow_draft,a.candidate)
        elif a.cmd=="approve-input":s=approve_input(a.run,a.reviewer,a.confirm)
        elif a.cmd=="import-report":s=import_report(a.run,a.report,a.confirm)
        elif a.cmd=="render":s=render(a.run,a.font)
        else:s=review_report(a.run,a.reviewer,a.confirm)
        print(json.dumps({"stage":s["stage"],"execution":s["execution"]}))
        return 0 if s["stage"]!="render-blocked" else 3
    except Exception as exc:
        print(json.dumps({"status":"blocked","error_type":type(exc).__name__}));return 2
if __name__=="__main__":raise SystemExit(main())
