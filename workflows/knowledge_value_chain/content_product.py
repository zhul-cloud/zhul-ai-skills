"""K05/K06 staged local editorial and product experiment pilot. No model/network/action."""
import argparse
from datetime import date
import json
from pathlib import Path
import re
import sys
import bridge

p = bridge.pipeline
need = bridge.need
digest = bridge.canonical_digest
CHANNELS = ("wechat","xiaohongshu","douyin")
ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}\Z")
VERSION = re.compile(r"\d+\.\d+\.\d+\Z")

def obj(x, keys, label):
    need(isinstance(x,dict) and set(x)==set(keys.split()),"invalid "+label)
    return x

def text(x):
    need(isinstance(x,str) and bool(x.strip()) and len(x)<=12000,
         "nonempty bounded editorial text required")
    return x.strip()

def ident(x):
    need(isinstance(x,str) and ID.fullmatch(x),"opaque ID required")
    return x

def version(x):
    need(isinstance(x,str) and VERSION.fullmatch(x),"version required")
    return x

def seal(x, key):
    return {**x,key:digest(x)}

def check_seal(x,key):
    need(isinstance(x,dict) and bridge.is_hash(x.get(key)) and
         digest({k:v for k,v in x.items() if k!=key})==x[key],"artifact mismatch")

def check_scope(scope, artifact, use, cohort):
    obj(scope,"artifact_sha256 use cohort review owner rights non_sensitive review_ref owner_ref","scope")
    need(scope["artifact_sha256"]==artifact and scope["use"]==use and scope["cohort"]==cohort,
         "approval scope, cohort or revision mismatch")
    need(scope["review"]=="independent-reported" and scope["owner"]=="owner-reported"
         and scope["rights"] is True and scope["non_sensitive"] is True,
         "separate reported review, rights and owner approval required")
    need(ident(scope["review_ref"])!=ident(scope["owner_ref"]),"separate evidence references required")
    # These are declarations; no authentication, independent review, release or external actions.

def check_asset(report):
    need(report.get("status")=="draft-ready" and report.get("integrity")=="record-reference-and-text-matched",
         "usable bridge draft required")
    need(report.get("cohort") in ("synthetic","owner-reported"),"cohort required")
    a=report["knowledge_draft"]
    check_seal(a,"asset_sha256")
    need(a["authorization"]=="draft-only" and a["effect_evidence"]=="not-run","unsupported asset state")
    ident(a["knowledge_id"]);version(a["version"])
    claims=a["claims"]; source=report["source"]
    need(isinstance(claims,list) and 0<len(claims)<=50,"bounded claims required")
    for c in claims:
        need(c["source_id"]==source["id"] and c["source_digest"]==source["text_sha256"]
             and c["kind"] in ("source_view","design_inference") and bridge.is_hash(c["evidence_sha256"]),
             "claim provenance mismatch")
        text(c["statement"]);text(c["source_version"])
    return a

def content(report, req):
    obj(req,"app allow_draft report_sha256 scope topic audience thesis author_mode formats","content request")
    need(req["app"]=="content-assistant" and req["allow_draft"] is True,"explicit app and Draft consent required")
    need(req["report_sha256"]==digest(report),"bridge report mismatch")
    a=check_asset(report);cohort=report["cohort"]
    check_scope(req["scope"],a["asset_sha256"],"public-content-draft",cohort)
    need(req["author_mode"] in ("human-editorial","host-assisted-reported"),"author mode required")
    title,audience,thesis=[text(req[k]) for k in ("topic","audience","thesis")]
    formats=req["formats"];obj(formats,"wechat xiaohongshu douyin","channel drafts")
    # Authors supply genuinely independent wording per channel; mechanically attach shared claim IDs.
    # Evidence linkage is not semantic accuracy, originality, verified experience or platform compliance.
    result={}
    for channel in CHANNELS:
        f=obj(formats[channel],"title opening sections closing","channel")
        header,opening,closing=[text(f[k]) for k in ("title","opening","closing")]
        rows=f["sections"];need(isinstance(rows,list) and 1<=len(rows)<=30,"bounded channel sections required")
        mapped=[]
        for row in rows:
            obj(row,"text claims","section")
            refs=row["claims"]
            need(isinstance(refs,list) and bool(refs) and all(type(i) is int and 1<=i<=len(a["claims"]) for i in refs)
                 and len(set(refs))==len(refs),"invalid claim references")
            mapped.append({"text":text(row["text"]),"claims":refs})
        need(set(i for row in mapped for i in row["claims"])==set(range(1,len(a["claims"])+1)),
             "each channel must cover shared claims in this pilot")
        result[channel]={"title":header,"opening":opening,"sections":mapped,"closing":closing}
    return seal({"schema_version":"0.1.0","cohort":cohort,"knowledge_id":a["knowledge_id"],
        "knowledge_version":a["version"],"knowledge_sha256":a["asset_sha256"],"bridge_report_sha256":req["report_sha256"],
        "topic":title,"audience":audience,"thesis":thesis,"limitations":a["limitations"],
        "claims":a["claims"],"formats":result,"author_mode":req["author_mode"],"scope_reported":req["scope"],
        "status":"content-draft","independent_review_verified":False,"rights_verified":False,
        "model_execution":"not-run-by-program","published":False,"release_authorized":False},"content_sha256")

def markdown(pack,channel):
    check_seal(pack,"content_sha256")
    f=pack["formats"][channel]
    prefix={"wechat":"论点","xiaohongshu":"卡片","douyin":"镜头 / 口播"}[channel]
    chunks=["# "+f["title"],"【草稿｜发布前独立审查】",f["opening"]]
    for i,row in enumerate(f["sections"],1):
        chunks += ["## "+prefix+" "+str(i),row["text"],"证据编号："+", ".join(str(x) for x in row["claims"])]
        if channel=="douyin":chunks.append("画面建议：原创文字卡；素材另审。")
    chunks += [f["closing"],"适用边界："+pack["limitations"],
        "来源索引：", *[f"{i}. {c['source_id']} @ {c['source_version']} / {c['kind']} / 文本摘要 {c['source_digest']}"
        for i,c in enumerate(pack["claims"],1)]]
    return "\n\n".join(chunks)+"\n"

def product(pack, req):
    check_seal(pack,"content_sha256")
    need(pack["status"]=="content-draft" and pack["published"] is False,"draft content only")
    obj(req,"allow_draft scope product_id version problem demand_hypothesis format items experiment","product request")
    need(req["allow_draft"] is True,"Draft consent required")
    cohort=pack["cohort"];check_scope(req["scope"],pack["content_sha256"],"commercial-product-draft",cohort)
    need(req["format"]=="checklist","only checklist prototype supported")
    items=req["items"];need(isinstance(items,list) and 1<=len(items)<=50,"checklist required")
    for row in items:
        obj(row,"action done_when claim","checklist item")
        text(row["action"]);text(row["done_when"])
        need(type(row["claim"]) is int and 1<=row["claim"]<=len(pack["claims"]),"invalid product claim")
    e=obj(req["experiment"],"id cohort_id currency start end min_qualified min_paid min_net","experiment")
    ident(e["id"]);ident(e["cohort_id"])
    need(e["currency"] in ("CNY","USD"),"currency required")
    start,end=date.fromisoformat(e["start"]),date.fromisoformat(e["end"]);need(start<end,"invalid window")
    for k in ("min_qualified","min_paid"):
        need(type(e[k]) is int and e[k]>0,"positive predeclared threshold required")
    need(e["min_paid"]<=e["min_qualified"],"inconsistent thresholds")
    p.decimal(e["min_net"],"min_net")
    return seal({"schema_version":"0.1.0","cohort":cohort,"content_sha256":pack["content_sha256"],
         "knowledge_sha256":pack["knowledge_sha256"],"product_id":ident(req["product_id"]),"version":version(req["version"]),
         "audience":pack["audience"],"problem":text(req["problem"]),"demand_hypothesis":text(req["demand_hypothesis"]),
         "format":"checklist","items":items,"limitations":pack["limitations"],"experiment":e,
         "scope_reported":req["scope"],"status":"product-draft","not_for_sale":True,"rights_verified":False,
         "release_authorized":False},"product_sha256")

def product_markdown(prod):
    check_seal(prod,"product_sha256")
    chunks=["# "+prod["problem"],"【产品草稿｜不可出售】","目标用户："+prod["audience"],
            "需求假设："+prod["demand_hypothesis"]]
    for row in prod["items"]:
        chunks.append("- [ ] "+row["action"]+"；完成标准："+row["done_when"]+"（知识证据 "+str(row["claim"])+"）")
    chunks += ["适用边界："+prod["limitations"],"知识版本摘要："+prod["knowledge_sha256"],
               "产品版本："+prod["product_id"]+" @ "+prod["version"],"真实需求、使用权和商业效果尚待验证。"]
    return "\n\n".join(chunks)+"\n"

def assess(prod, observation=None):
    check_seal(prod,"product_sha256")
    need(prod["status"]=="product-draft" and prod["not_for_sale"] is True,"draft product required")
    result={"product_sha256":prod["product_sha256"],"cohort":prod["cohort"],"actual_monetization_verified":False,
            "independent_reconciliation":"not-run","release_authorized":False}
    if observation is None:
        return {**result,"status":"pending","calculation":None,"recommendation":"collect-authorized-evidence"}
    obs=obj(observation,"product_sha256 experiment_id cohort_id start end evidence_refs metrics qualitative","observation")
    e=prod["experiment"];need(obs["product_sha256"]==prod["product_sha256"],"product or experiment revision mismatch")
    need((obs["experiment_id"],obs["cohort_id"],obs["start"],obs["end"])==(e["id"],e["cohort_id"],e["start"],e["end"]),
         "experiment cohort/window mismatch")
    refs=obs["evidence_refs"];need(isinstance(refs,list) and len(refs)>=2 and len(set(refs))==len(refs),"distinct evidence references required")
    for ref in refs:ident(ref)
    qualitative=obs["qualitative"]
    need(isinstance(qualitative,list) and len(qualitative)<=50,"bounded qualitative feedback required")
    signals=[]
    for signal in qualitative:
        obj(signal,"kind evidence_ref summary proposed_change","feedback signal")
        need(signal["kind"] in ("need","usability","objection","refund","other") and signal["evidence_ref"] in refs,"unknown qualitative evidence")
        signals.append({"kind":signal["kind"],"evidence_ref":signal["evidence_ref"],"summary":text(signal["summary"]),"proposed_change":text(signal["proposed_change"]),"status":"review-candidate"})
    m=obj(obs["metrics"],"evidence_type currency views interactions qualified_needs paid_orders gross_revenue refunds fees other_cost hours hourly_cost","metrics")
    need(m["currency"]==e["currency"],"currency mismatch")
    # The shared offline calculator validates nested cohort, integral counts and finite nonnegative amounts.
    calc=p.feedback(m,prod["cohort"])
    met=(p.decimal(m["qualified_needs"],"qualified_needs")>=e["min_qualified"] and
        p.decimal(m["paid_orders"],"paid_orders")>=e["min_paid"] and
        p.Decimal(calc["net_after_time_cost"])>=p.decimal(e["min_net"],"min_net"))
    return {**result,"status":"synthetic-calculation" if prod["cohort"]=="synthetic" else "reported-unverified",
            "calculation":calc,"thresholds_met":met,"evidence_refs":refs,"improvement_candidates":signals,
            "recommendation":"review-next-small-test" if met else "revise-or-stop",
            "pre_registration_verified":False}

def run(stage, payload):
    if stage=="content":
        obj(payload,"bridge_report request","content payload")
        return content(payload["bridge_report"],payload["request"])
    if stage=="product":
        obj(payload,"content_pack request","product payload")
        return product(payload["content_pack"],payload["request"])
    if stage=="feedback":
        obj(payload,"product observation","feedback payload")
        return assess(payload["product"],payload["observation"])
    raise bridge.BridgeError("unsupported stage")

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage",choices=("content","product","feedback"))
    parser.add_argument("--input",type=Path,required=True)
    parser.add_argument("--out",type=Path,required=True)
    parser.add_argument("--confirm-local-read",action="store_true")
    args=parser.parse_args()
    try:
        p.check_output(args.out)
        need(args.confirm_local_read,"explicit local read confirmation required")
        payload=bridge.json_load(bridge.read_local(args.input.parent,args.input.name,p.MAX_BYTES))
        result=run(args.stage,payload)
        args.out.mkdir(mode=0o700,parents=False,exist_ok=False)
        (args.out/"report.json").write_text(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False)+"\n",encoding="utf-8")
        if args.stage=="content":
            for channel in CHANNELS:
                (args.out/(channel+".md")).write_text(markdown(result,channel),encoding="utf-8")
        if args.stage=="product":
            (args.out/"checklist.md").write_text(product_markdown(result),encoding="utf-8")
        print("Local "+args.stage+" draft; no publication, independent approval or commercial verification.")
        return 0
    except (ValueError,TypeError,KeyError,OSError,ArithmeticError,AttributeError) as exc:
        print("Blocked: "+type(exc).__name__,file=sys.stderr)
        return 2

if __name__=="__main__":
    raise SystemExit(main())
