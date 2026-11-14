"""Offline input schema/semantic checks and advisory routing."""
import argparse
import ipaddress
import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit
from jsonschema import Draft202012Validator
ROOT=Path(__file__).resolve().parent
SCHEMA=json.loads((ROOT/"input-schema.json").read_text(encoding="utf-8"))
Draft202012Validator.check_schema(SCHEMA)

def require(ok,message):
    if not ok: raise ValueError(message)
def domain_ok(host):
    if not host: return False
    try: ipaddress.ip_address(host); return True
    except ValueError: pass
    try: host=host.encode("idna").decode("ascii")
    except UnicodeError: return False
    return len(host)<=253 and "." in host and all(re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?",s) for s in host.rstrip(".").split("."))
def fields(data):
    for key,value in data["customer"].items(): yield "customer."+key,value
    for key,value in data["inquiry"].items():
        if key=="products":
            for i,row in enumerate(value):
                for k,v in row.items(): yield f"inquiry.products.{i}.{k}",v
        else: yield "inquiry."+key,value
    for key,value in data["context"].items(): yield "context."+key,value

def check(data):
    Draft202012Validator(SCHEMA).validate(data)
    ids={s["id"] for s in data["sources"]}
    require(len(ids)==len(data["sources"]),"duplicate source id")
    for path,f in fields(data):
        v,status,refs=f["value"],f["status"],f["source_ids"]
        require(set(refs)<=ids,"unknown source reference: "+path)
        if status in {"unknown","conflict"}:
            require(v is None,"unknown/conflict must lack value: "+path)
            if status=="conflict":require(len(refs)>=2,"conflict needs two sources: "+path)
        else:
            require(v is not None and bool(refs),"value requires provenance: "+path)
            if isinstance(v,str):require(bool(v.strip()),"blank value: "+path)
        if v is None:continue
        if path=="customer.website":
            require(not any(c.isspace() or ord(c)<32 for c in v),"website whitespace")
            u=urlsplit(v)
            require(u.scheme in {"http","https"} and not u.username and not u.password and domain_ok(u.hostname),"invalid website")
            _=u.port
        if path=="customer.email":
            require(bool(re.fullmatch(r"[^\s@]+@[^\s@]+",v)) and domain_ok(v.rsplit("@",1)[1]),"invalid email")
        if path=="inquiry.required_delivery_date":
            require(bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}",v)),"date format")
            date.fromisoformat(v)
    return True

def route(data):
    check(data)
    conflicts=[p for p,f in fields(data) if f["status"]=="conflict"]
    identity=any(data["customer"][k]["value"] is not None for k in ("company_name","website","email"))
    inquiry=data["inquiry"]
    demand=inquiry["raw_message"]["value"] is not None or any(row[k]["value"] is not None for row in inquiry["products"] for k in ("brand","model"))
    mode="conflict" if conflicts else "full" if identity and demand else "company_only" if identity else "inquiry_only" if demand else "insufficient_input"
    steps={"full":["customer-research","customer-qualification"],"company_only":["customer-research"],"inquiry_only":["customer-qualification"]}.get(mode,[])
    return {"mode":mode,"status":"planned" if steps else "needs-input","skills":steps,"conflicts":conflicts,"execution":"not-run","research_requested":data["execution_options"]["research_mode"]=="public-research-requested","authorization":"not-assessed"}

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("input",type=Path);a=p.parse_args()
    try: result=route(json.loads(a.input.read_text(encoding="utf-8")))
    except Exception as e:
        print(json.dumps({"status":"invalid","error_type":type(e).__name__}));raise SystemExit(2)
    print(json.dumps(result,ensure_ascii=False))
