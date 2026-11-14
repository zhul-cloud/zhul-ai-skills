"""Offline contract validation. Not a general JSON Schema validator or fact checker."""
import json
from pathlib import Path
from decimal import Decimal
ROOT=Path(__file__).resolve().parent
CAT=json.loads((ROOT/"field-catalog.json").read_text(encoding="utf-8"))
def check(report):
    def req(ok,msg):
        if not ok: raise ValueError(msg)
    req(report["contract_id"]==CAT["contract_id"] and report["version"]==CAT["version"],"contract")
    req(report["route"] in CAT["route_skips"],"route")
    evidence={x["id"] for x in report["evidence"]}
    req(len(evidence)==len(report["evidence"]),"duplicate evidence")
    req(all(x["source"] and x["date"] and x["entity_match"] for x in report["evidence"]),"evidence metadata")
    fields=report["fields"]
    req(set(fields)=={g["id"] for g in CAT["groups"]},"group coverage")
    skipped={g for s in CAT["sections"] if s["id"] in CAT["route_skips"][report["route"]] for g in s["groups"]}
    for group in CAT["groups"]:
        gid=group["id"]
        req(set(fields[gid])=={f["id"] for f in group["fields"]},"field coverage "+gid)
        for field in fields[gid].values():
            req(set(field)=={"value","status","evidence","note"},"field keys")
            req(field["status"] in CAT["statuses"] and bool(field["note"].strip()),"field status/note")
            req(set(field["evidence"])<=evidence,"unknown evidence")
            if field["status"] in {"已确认","推断"}:
                req(bool(field["evidence"]) and field["value"] is not None,"unsupported assertion")
            if gid in skipped:
                req(field["status"]=="不适用" and field["value"] is None,"skipped field")
    eligible=report["policy_status"]=="approved" and bool(report["policy_approval"]) and report["material_risk"]=="reviewed-no-material-findings"
    for name, weights in CAT["scorecards"].items():
        card=report["scores"][name]
        req(set(card["dimensions"])==set(weights),"score dimensions")
        for row in card["dimensions"].values():
            req(bool(row["basis"].strip()) and set(row["evidence"])<=evidence,"score evidence")
            if row["score"] is not None:
                req(type(row["score"]) in (int,float) and 1<=row["score"]<=5 and bool(row["evidence"]),"unsupported score")
        total=card["total"]
        if total is not None:
            req(eligible and all(row["score"] is not None for row in card["dimensions"].values()),"total blocked")
            req(not (name=="followup" and report["route"]!="full") and not (name=="authenticity" and report["route"]=="inquiry_only"),"route score")
            calculated=sum(Decimal(str(card["dimensions"][key]["score"]))*weight/100 for key,weight in weights.items())
            req(Decimal(str(total))==calculated,"weighted total mismatch")
    total=report["scores"]["followup"]["total"]
    if total is None:
        req(fields["summary"]["total_score"]["value"] is None,"unscored summary")
        req(fields["summary"]["priority"]["value"]=="暂缓最终分级" and fields["decision"]["priority"]["value"]=="暂缓最终分级","priority blocked")
    else:
        req(report["scores"]["authenticity"]["total"] is not None and report["scores"]["authenticity"]["total"]==report["scores"]["followup"]["dimensions"]["authenticity"]["score"],"authenticity mismatch")
        expected="立即重点跟进" if total>=4 else "正常跟进" if total>=3 else "低优先级" if total>=2 else "不建议跟进"
        req(fields["summary"]["priority"]["value"]==expected and fields["decision"]["priority"]["value"]==expected,"priority mismatch")
        req(Decimal(fields["summary"]["total_score"]["value"])==Decimal(str(total)),"summary score mismatch")
    pdf=report["pdf"]
    req(pdf["status"] in {"pending","blocked","rendered-reviewed"},"pdf status")
    if pdf["status"]=="rendered-reviewed":
        req(bool(pdf["path"] and pdf["review"]),"missing pdf review record")
        req(fields["pdf"]["status"]["value"]=="已生成并复核","pdf status mismatch")
    else:
        req(pdf["path"] is None and pdf["review"] is None,"false pdf delivery")
        req(fields["pdf"]["status"]["value"] in {"未生成","待生成"},"pdf status mismatch")
    return True

if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("report",type=Path)
    a=p.parse_args()
    check(json.loads(a.report.read_text(encoding="utf-8")))
    print("Supported semantic checks passed; evidence, schema and actual PDF require separate checks.")
