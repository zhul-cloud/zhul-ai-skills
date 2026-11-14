"""Deterministic normalization of already mapped candidate JSON, no extraction."""
import argparse
import copy
import json
from pathlib import Path
from urllib.parse import urlsplit,urlunsplit
from validate import check,route,require

CUSTOMER=("company_name","website","country","contact_name","email","phone","whatsapp")
INQUIRY=("raw_message","source","required_delivery_date")
CONTEXT=("customer_history","quotation_history")
PRODUCT=("brand","model","quantity")
def unknown():return {"value":None,"status":"unknown","source_ids":[]}
def keys(obj,allowed):
    require(isinstance(obj,dict) and set(obj)<=set(allowed),"unknown or non-object input keys")
def field(obj,name):
    if name not in obj:return unknown()
    f=copy.deepcopy(obj[name])
    keys(f,("value","status","source_ids"))
    require(set(f)=={"value","status","source_ids"},"field shape")
    v=f["value"]
    if isinstance(v,str) and name!="quantity":
        if not v.strip():
            require(f["status"]=="unknown" and not f["source_ids"],"blank sourced value")
            f["value"]=None
        elif name!="raw_message":
            f["value"]=v.strip()
        if name=="email" and f["value"] and "@" in f["value"]:
            a,b=f["value"].rsplit("@",1);f["value"]=a+"@"+b.lower()
        if name=="website" and f["value"]:
            u=urlsplit(f["value"])
            require(u.scheme in {"http","https"} and not u.username and not u.password and u.hostname,"invalid URL")
            require(not any(c.isspace() or ord(c)<32 for c in f["value"]),"invalid URL whitespace")
            host=u.hostname.lower()
            if ":" in host:host="["+host+"]"
            port=u.port
            f["value"]=urlunsplit((u.scheme,host+(":"+str(port) if port is not None else ""),u.path,u.query,u.fragment))
    return f
def normalize(raw):
    keys(raw,("schema_version","scenario","sources","customer","inquiry","context","execution_options"))
    require(raw.get("schema_version")=="1.0.0" and raw.get("scenario")=="customer-due-diligence","contract version/scenario")
    customer=raw.get("customer",{});inquiry=raw.get("inquiry",{});context=raw.get("context",{})
    keys(customer,CUSTOMER);keys(inquiry,(*INQUIRY,"products"));keys(context,CONTEXT)
    products=inquiry.get("products",[])
    require(isinstance(products,list),"products must be array")
    normalized=[]
    for product in products:
        keys(product,PRODUCT);normalized.append({k:field(product,k) for k in PRODUCT})
    options=raw.get("execution_options",{})
    keys(options,("research_mode","output_language","output_formats"))
    data={"schema_version":"1.0.0","scenario":"customer-due-diligence","sources":copy.deepcopy(raw.get("sources",[])),
        "customer":{k:field(customer,k) for k in CUSTOMER},
        "inquiry":{**{k:field(inquiry,k) for k in INQUIRY},"products":normalized},
        "context":{k:field(context,k) for k in CONTEXT},
        "execution_options":{"research_mode":"provided-only","output_language":"zh-CN","output_formats":["markdown","pdf"],**copy.deepcopy(options)}}
    check(data);return data
def write_new(path,data):
    with Path(path).open("x",encoding="utf-8") as f:json.dump(data,f,ensure_ascii=False,indent=2)
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("input",type=Path);p.add_argument("--out",required=True,type=Path);a=p.parse_args()
    try:
        data=normalize(json.loads(a.input.read_text(encoding="utf-8")));write_new(a.out,data);result=route(data)
    except Exception as e:
        print(json.dumps({"status":"invalid","error_type":type(e).__name__}));raise SystemExit(2)
    print(json.dumps(result,ensure_ascii=False))
