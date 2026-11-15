"""K04.5: offline, explicit capture-to-plan/draft handoff; never fetches or publishes."""
import argparse
from datetime import datetime, timezone
import importlib.util
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

intake = load("kvc_bridge_intake", HERE / "online_intake.py")
pipeline = load("kvc_bridge_pipeline", HERE / "pipeline.py")
preview = load("kvc_bridge_preview", ROOT / "applications/knowledge-assistant/preview.py")
HEX = re.compile(r"[a-f0-9]{64}\Z")
MAX_RECORD = 64_000
RECORD_KEYS = set(json.loads((HERE / "source-record-schema.json").read_text(encoding="utf-8"))["required"])
REQUEST_KEYS = {"app", "allow_draft", "intent", "task_id", "cohort", "record_sha256",
                "text_sha256", "category", "read_authorized", "derive_authorized",
                "value", "comparison", "identity", "editorial"}
INTENTS = {"learn", "collect", "evaluate", "compare", "distill", "stop"}

class BridgeError(ValueError):
    pass

def need(ok, message):
    if not ok:
        raise BridgeError(message)

def canonical_digest(value):
    return pipeline.digest(pipeline.canonical(value))

def is_hash(value):
    return isinstance(value, str) and HEX.fullmatch(value) is not None

def nonempty(value):
    return isinstance(value, str) and bool(value.strip())

def json_load(data):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            need(key not in result, "duplicate JSON key")
            result[key] = value
        return result
    def invalid(value):
        raise BridgeError("non-finite JSON value")
    return json.loads(data.decode("utf-8"), object_pairs_hook=unique, parse_constant=invalid)

def validate_record(record):
    need(isinstance(record,dict) and set(record)==RECORD_KEYS,"unexpected source record fields")
    supplied = record["source_type"]=="provided-text"
    need((supplied and record["schema_version"]=="0.1.1") or (record["source_type"]=="url" and record["schema_version"]=="0.1.0"),"unsupported capture version")
    need(isinstance(record["source_id"],str) and intake.SOURCE_ID.fullmatch(record["source_id"]),"invalid source ID")
    need(isinstance(record["locator"],str),"missing locator")
    try:
        if supplied:
            need(record["locator"]=="provided:"+record["source_id"] and record["adapter"]=="provided-text","invalid supplied record")
        else:
            host = urlsplit(record["locator"]).hostname
            normalized_host, _ = intake.normalize(record["locator"], {host})
            need(record["adapter"]==intake.platform(normalized_host),"adapter mismatch")
        dt = datetime.fromisoformat(record["observed_at"])
    except (ValueError,TypeError,AttributeError) as exc:
        raise BridgeError("invalid capture locator or time") from exc
    need(dt.tzinfo is not None and dt.utcoffset() is not None,"capture time needs offset")
    need(record["license"]=="unknown" and record["author"] is None and record["title"] is None,
         "capture metadata cannot grant identity or rights")
    need(record["read_scope"]==("provided-candidate" if supplied else "public-candidate"),"unexpected capture scope")
    need(all(record[k] is False for k in ("derive_authorized","publication_draft_authorized","commercial_draft_authorized")),
         "capture cannot grant downstream permission")
    if supplied:
        need(record["status"]=="partial" and record["coverage"]=="user-supplied UTF-8 text only; original medium not independently inspected" and is_hash(record["text_sha256"]) and record["source_sha256"]==record["text_sha256"] and record["reason"] is None,"invalid supplied text record")
    elif record["status"]=="blocked":
        need(record["coverage"]=="not-read" and nonempty(record["reason"]) and record["source_sha256"] is None
             and record["text_sha256"] is None,"invalid blocked capture")
    elif record["status"]=="partial":
        need(((record["adapter"]=="public-web" and record["coverage"]=="supplied HTTPS response text only; not verified article/main content")
              or (record["adapter"]=="wechat" and record["coverage"]==intake.WECHAT_COVERAGE
                  and normalized_host==intake.WECHAT_HOST and intake.WECHAT_PATH.fullmatch(urlsplit(record["locator"]).path)))
             and is_hash(record["source_sha256"]) and is_hash(record["text_sha256"]) and record["reason"] is None,
             "invalid partial capture")
    else:
        raise BridgeError("unsupported capture status")

def validate_request(record, request):
    need(isinstance(request,dict) and set(request)==REQUEST_KEYS,"unexpected request fields")
    need(request["app"]=="knowledge-assistant" and request["allow_draft"] is True,"explicit application and Draft consent required")
    need(isinstance(request["task_id"],str) and preview.ID.fullmatch(request["task_id"]),"opaque task ID required")
    need(request["intent"] in INTENTS,"only learning/assessment/draft routes supported")
    need(request["cohort"] in ("synthetic","owner-reported"),"explicit evidence cohort required")
    need(request["category"] in ("knowledge","product","sensitive","unknown"),"invalid category")
    need(type(request["read_authorized"]) is bool and type(request["derive_authorized"]) is bool,"explicit scope declarations required")
    need(request["value"] in preview.ENUMS["value"] and request["comparison"] in preview.ENUMS["comparison"],"invalid editorial decision")
    need(is_hash(request["record_sha256"]) and request["record_sha256"]==canonical_digest(record),"stale or mismatched record")
    need(request["text_sha256"]==record["text_sha256"],"stale or mismatched text reference")
    if request["identity"] is not None:
        identity=request["identity"]
        need(isinstance(identity,dict) and set(identity)=={"title","author","license","source_version"},"invalid identity declaration")
        need(all(nonempty(v) and v.strip().lower() not in ("unknown","unverified","未核实","未知") for v in identity.values()),
             "source identity/license/version still unknown")
    if request["identity"] is not None:
        license_value=request["identity"]["license"].strip().lower()
        need(license_value not in pipeline.UNRESOLVED_LICENSES,"unresolved license")
        need((license_value=="synthetic-original") == (request["cohort"]=="synthetic"),"synthetic license and cohort mismatch")
    need(request["editorial"] is None or isinstance(request["editorial"],dict),"invalid editorial input")

def bridge(record, text_bytes, request):
    validate_record(record)
    validate_request(record,request)
    result={"schema_version":"0.1.0","cohort":request["cohort"],"task_id":request["task_id"],
            "source":{"id":record["source_id"],"source_type":record["source_type"],"adapter":record["adapter"],"status":record["status"],
                      "coverage":record["coverage"],"record_sha256":request["record_sha256"],
                      "response_sha256_reported":record["source_sha256"] if record["source_type"]=="url" else None,
                      "supplied_payload_sha256":record["source_sha256"] if record["source_type"]=="provided-text" else None,"text_sha256":record["text_sha256"],
                      "original_response_reverified":False},
            "integrity":"record-reference-matched","status":"blocked","plan":None,"knowledge_draft":None,
            "feedback":{"status":"pending","actual_monetization_verified":False},
            "source_rights_verified":False,"independent_review":"not-run","model_execution":"not-run",
            "registration_executed":False,"published":False,"release_authorized":False}
    if request["intent"]=="stop":
        result.update(status="stopped",reason="No further action")
        return result
    if request["category"]!="knowledge" or request["read_authorized"] is not True:
        result["reason"]="Source excluded or read scope not cleared"
        return result
    if record["status"]=="blocked":
        need(text_bytes is None,"blocked capture must not have text")
        result.update(status="needs-input", reason="Capture unavailable; request a new authorized excerpt/capture; no automatic retry")
        return result
    need(isinstance(text_bytes,bytes) and len(text_bytes)<=intake.MAX_BYTES,"missing or oversized captured text")
    need(intake.sha(text_bytes)==record["text_sha256"],"captured text changed")
    text=text_bytes.decode("utf-8")
    need(bool(text.strip()),"empty captured text")
    result["integrity"]="record-reference-and-text-matched"
    # Never derive permission from capture. Operator declarations are unverified, explicitly scoped,
    # only eligible for a private draft, not authorization for publication, registration or use.
    plan=preview.make_plan(app=request["app"],allow_draft=True,intent=request["intent"],
        task_id=request["task_id"],source_status="provided" if record["source_type"]=="provided-text" else "partial",category="knowledge",read_scope="confirmed",
        derive_scope="confirmed" if request["derive_authorized"] else "unknown",
        value=request["value"],comparison=request["comparison"])
    result.update(status=plan["status"],plan=plan,reason=plan["reason"])
    if plan["selected_skills"]!=["knowledge-distiller"] or plan["status"]!="planned":
        return result
    if request["identity"] is None or request["editorial"] is None:
        result.update(status="needs-input",reason="Provide actual source identity/license/version and human editorial evidence")
        return result
    editorial=request["editorial"]
    need(isinstance(editorial.get("claims"),list) and all(isinstance(c,dict) and c.get("source_id")==record["source_id"] for c in editorial["claims"]),
         "only this capture may support the draft")
    need(editorial.get("decision")=="increment" and editorial.get("approval_scope")=="draft-only",
         "only private increment draft permitted")
    identity=request["identity"]
    # Reuse the existing evidence mapper, scoped to the exact captured UTF-8 bytes.
    # It checks presence, not semantic fidelity. Do not call downstream content/product/feedback logic.
    asset=pipeline.curate({"sources":[{"id":record["source_id"],"derive_authorized":True}],"editorial":editorial},
        [{"id":record["source_id"],"version":identity["source_version"],"sha256":record["text_sha256"]}],
        {record["source_id"]:text})
    result.update(status="draft-ready",reason="Human editorial draft; source rights and semantic fidelity still unverified",
        knowledge_draft=asset, source_identity_reported=identity)
    return result

def provided_record(source_id, data):
    """Record exact supplied UTF-8 bytes; no assertion about original document or network."""
    need(isinstance(source_id,str) and intake.SOURCE_ID.fullmatch(source_id),"invalid source ID")
    need(isinstance(data,bytes) and len(data)<=intake.MAX_BYTES and bool(data.decode("utf-8").strip()),"bounded UTF-8 text required")
    h=intake.sha(data)
    return {"schema_version":"0.1.1","source_id":source_id,"source_type":"provided-text",
       "adapter":"provided-text","locator":"provided:"+source_id,"observed_at":datetime.now(timezone.utc).isoformat(),
       "status":"partial","coverage":"user-supplied UTF-8 text only; original medium not independently inspected",
       "source_sha256":h,"text_sha256":h,"license":"unknown","author":None,"title":None,
       "read_scope":"provided-candidate","derive_authorized":False,"publication_draft_authorized":False,
       "commercial_draft_authorized":False,"reason":None}

def read_local(root,name,limit):
    need(root.is_dir() and not root.is_symlink(),"approved local directory required")
    f=root/name
    need(not f.is_symlink() and f.is_file(),"missing or linked local file")
    need(f.stat().st_size<=limit,"local file too large")
    with f.open("rb") as handle:
        data=handle.read(limit+1)
    need(len(data)<=limit,"local file too large")
    return data

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--capture",type=Path,required=True)
    parser.add_argument("--request",type=Path,required=True)
    parser.add_argument("--confirm-local-read",action="store_true")
    parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args()
    try:
        pipeline.check_output(args.out)
        need(args.confirm_local_read,"explicit local read confirmation required")
        request=json_load(read_local(args.request.parent,args.request.name,pipeline.MAX_BYTES))
        record=json_load(read_local(args.capture,"source-record.json",MAX_RECORD))
        validate_record(record)
        validate_request(record,request)
        text=None
        if request["intent"]!="stop" and request["category"]=="knowledge" and request["read_authorized"]:
            if record["status"]=="partial":
                text=read_local(args.capture,"source-text.txt",intake.MAX_BYTES)
            else:
                need(not (args.capture/"source-text.txt").exists() and not (args.capture/"source-text.txt").is_symlink(),
                     "blocked capture has unexpected text file")
        result=bridge(record,text,request)
        # New private local folder only; no source overwrites or persistence into registry.
        args.out.mkdir(mode=0o700,parents=False,exist_ok=False)
        with (args.out/"bridge-report.json").open("x",encoding="utf-8") as f:
            json.dump(result,f,ensure_ascii=False,indent=2,allow_nan=False)
            f.write("\n")
        print("Local bridge result: "+result["status"]+"; no model, registration or publication.")
        return 0 if result["status"] in ("planned","draft-ready","reuse-reference","stopped") else 2
    except (BridgeError,pipeline.GateError,ValueError,TypeError,KeyError,OSError,UnicodeError) as exc:
        # Do not echo source data, paths or editorial text in error output.
        print("Bridge blocked: "+type(exc).__name__,file=sys.stderr)
        return 2

if __name__=="__main__":
    raise SystemExit(main())
