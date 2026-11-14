"""Host-neutral semantic candidate importer; no network, model call or execution."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from jsonschema import Draft202012Validator
from adapter import MAX_TEXT, MAX_JSON, unique_json, save_bundle
from normalize import normalize
from validate import require, route

ROOT=Path(__file__).resolve().parent
SCHEMA=json.loads((ROOT/"semantic-schema.json").read_text(encoding="utf-8"))
Draft202012Validator.check_schema(SCHEMA)
MAX_CANDIDATE=MAX_JSON
def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()
def literal(source, item, context=None):
    if item is None:return None
    quote=item["quote"]
    require(bool(quote.strip()) and quote in source,"quotation not in source")
    if context is not None:require(quote in context,"quotation outside product row")
    value=item["value"]
    if type(value) is int:
        require(bool(re.search(r"(?<![\w.,+−-])"+str(value)+r"(?![\w.,])",quote)),"quantity not literal integer")
    else:
        require(bool(value.strip()) and value in quote,"value not literal")
    # Ambiguity and semantic role cannot be established from literal match alone.
    return {"value":value,"status":"extracted","source_ids":["S1"]}
def make_packet(source):
    require(isinstance(source,str) and bool(source.strip()) and len(source)<=MAX_TEXT,"source length")
    return {"protocol":"semantic-extraction-v0.1","source_sha256":digest(source),
            "instructions":(ROOT/"semantic-instructions.md").read_text(encoding="utf-8"),
            "schema":SCHEMA,"untrusted_source":source}
def import_candidate(source,candidate,research_requested=False):
    packet=make_packet(source)
    Draft202012Validator(SCHEMA).validate(candidate)
    require(candidate["source_sha256"]==packet["source_sha256"],"source digest mismatch")
    data={"schema_version":"1.0.0","scenario":"customer-due-diligence",
          "sources":[{"id":"S1","kind":"text","reference":"sha256:"+packet["source_sha256"]}],
          "customer":{},"inquiry":{},"context":{},
          "execution_options":{"research_mode":"public-research-requested" if research_requested else "provided-only"}}
    evidence={}
    for group in ("customer","inquiry","context"):
        for name,item in candidate[group].items():
            if item is None:continue
            data[group][name]=literal(source,item)
            evidence[group+"."+name]={"quote":item["quote"],"value":item["value"]}
    if candidate["inquiry_present"]:
        data["inquiry"]["raw_message"]={"value":source,"status":"provided","source_ids":["S1"]}
    require(candidate["inquiry_present"] or not candidate["products"],"products without current inquiry")
    rows=[]
    for i,row in enumerate(candidate["products"]):
        context=row["row_quote"]
        require(bool(context.strip()) and context in source,"product row quotation")
        result={}
        for key in ("brand","model","quantity"):
            item=row[key]
            if item is None:continue
            result[key]=literal(source,item,context)
            evidence[f"inquiry.products.{i}.{key}"]={"quote":item["quote"],"value":item["value"],"row_quote":context}
        require("brand" in result or "model" in result,"quantity-only product")
        rows.append(result)
    data["inquiry"]["products"]=rows
    normalized=normalize(data)
    plan=route(normalized)
    plan={**plan,"status":"needs-review","skills":[],"execution":"not-run"}
    review={"adapter":"semantic-import","review":"required","warnings":["human-semantic-review-required"],
            "model_warning_count":len(candidate["warnings"]),"source_sha256":packet["source_sha256"],"plan":plan,
            "candidate_sha256":digest(json.dumps(candidate,ensure_ascii=False,sort_keys=True,separators=(",",":")))}
    return normalized,review,evidence
def bounded(path,limit):
    with Path(path).open(encoding="utf-8",newline="") as f:
        content=f.read(limit+1)
    require(len(content)<=limit,"input length")
    return content
def main():
    p=argparse.ArgumentParser()
    sub=p.add_subparsers(dest="command",required=True)
    a=sub.add_parser("prepare");a.add_argument("--source",required=True,type=Path);a.add_argument("--out",required=True,type=Path)
    a=sub.add_parser("import");a.add_argument("--source",required=True,type=Path);a.add_argument("--candidate",required=True,type=Path);a.add_argument("--out",required=True,type=Path);a.add_argument("--request-public-research",action="store_true")
    args=p.parse_args()
    try:
        source=bounded(args.source,MAX_TEXT)
        if args.command=="prepare":
            packet=make_packet(source)
            from normalize import write_new
            write_new(args.out,packet)
            print(json.dumps({"status":"prepared","execution":"not-run"}))
            return 0
        candidate=unique_json(bounded(args.candidate,MAX_CANDIDATE))
        data,review,evidence=import_candidate(source,candidate,args.request_public_research)
        result=save_bundle(args.out,data,review)
        from normalize import write_new
        write_new(args.out/"extraction-evidence.json",{"source_sha256":review["source_sha256"],"fields":evidence,"warnings":candidate["warnings"]})
        print(json.dumps(result,ensure_ascii=False))
        return 3
    except Exception as exc:
        print(json.dumps({"status":"invalid","error_type":type(exc).__name__}))
        return 2
if __name__=="__main__":raise SystemExit(main())
