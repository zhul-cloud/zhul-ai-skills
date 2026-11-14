"""P0 offline adapters: bounded text extraction and strict mapped JSON."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from normalize import normalize, write_new
from validate import route, require

MAX_TEXT=20000
MAX_JSON=2000000
LABELS={
    "company":"company_name","company name":"company_name","公司":"company_name","公司名称":"company_name",
    "website":"website","网址":"website","官网":"website",
    "email":"email","e-mail":"email","邮箱":"email",
    "country":"country","国家":"country",
    "contact":"contact_name","联系人":"contact_name",
    "phone":"phone","电话":"phone","whatsapp":"whatsapp",
    "inquiry":"raw_message","rfq":"raw_message","询盘":"raw_message",
    "channel":"source","渠道":"source",
    "delivery date":"required_delivery_date","要求到货日期":"required_delivery_date",
}
LINE=re.compile(r"^\s*([^:：\r\n]{1,40})\s*[:：]\s*(.*?)\s*$")
DEMAND=re.compile(r"\b(?:rfq|quote|quotation|need|require|purchase|price|lead time|availability|pcs|units)\b|询价|报价|采购|需要|交期|现货",re.I)
COMPANY_SUFFIX=re.compile(r"(?:\b(?:Ltd\.?|Limited|LLC|Inc\.?|GmbH|Pte\.?\s+Ltd\.?|Co\.?,?\s+Ltd\.?|Corporation)|有限公司|有限责任公司)$",re.I)
# Deliberately narrow, only explicit quantity + one-token brand + model.
PRODUCT=re.compile(r"(?<![\w.+-])([1-9]\d{0,8})\s*(?:pcs?\.?|units?)\s+([A-Za-z][A-Za-z0-9&.-]{0,30})\s+([A-Za-z0-9][A-Za-z0-9./_-]{2,79})(?=$|[\s,;])",re.I)
EMAIL=re.compile(r"[^@\s]+@[^@\s]+")
def source_field(value,status="extracted"):
    return {"value":value,"source_ids":["S1"],"status":status}

def unique_json(text):
    def pairs(items):
        obj={}
        for key,val in items:
            require(key not in obj,"duplicate JSON key")
            obj[key]=val
        return obj
    def nonfinite(value):
        raise ValueError("nonfinite JSON number")
    return json.loads(text,object_pairs_hook=pairs,parse_constant=nonfinite)

def adapt_json(text):
    require(isinstance(text,str) and len(text)<=MAX_JSON,"JSON length")
    data=normalize(unique_json(text))
    return data,{"adapter":"json","warnings":[],"review":"source-not-verified","plan":route(data)}

def adapt_text(text, mode="auto", research_requested=False):
    require(isinstance(text,str) and len(text)<=MAX_TEXT,"text length")
    require(mode in {"auto","company","inquiry"},"text mode")
    stripped=text.strip()
    candidate={"schema_version":"1.0.0","scenario":"customer-due-diligence","sources":[],
               "customer":{},"inquiry":{},"execution_options":{"research_mode":"public-research-requested" if research_requested else "provided-only"}}
    warnings=[]
    if stripped:
        digest=hashlib.sha256(text.encode("utf-8")).hexdigest()
        candidate["sources"]=[{"id":"S1","kind":"text","reference":"sha256:"+digest}]
        labeled={}
        unmatched=[]
        for line in text.splitlines():
            m=LINE.fullmatch(line)
            key=LABELS.get(m.group(1).strip().lower()) if m else None
            if key:
                if m.group(2):labeled.setdefault(key,[]).append(m.group(2))
                else:warnings.append("empty-label:"+key)
            elif line.strip():
                unmatched.append(line)
        for key,values in labeled.items():
            if len(set(values))>1:
                warnings.append("ambiguous-label:"+key)
                continue
            if key=="raw_message":continue
            target="customer" if key in {"company_name","website","email","country","contact_name","phone","whatsapp"} else "inquiry"
            candidate[target][key]=source_field(values[0])
        identity=any(k in candidate["customer"] for k in ("company_name","website","email"))
        standalone="\n" not in stripped and not labeled
        demand=bool(DEMAND.search("\n".join(unmatched))) or "raw_message" in labeled
        if mode=="company" and not labeled:
            if standalone and stripped.lower().startswith(("https://","http://")):
                candidate["customer"]["website"]=source_field(stripped,"provided")
            elif standalone and EMAIL.fullmatch(stripped):
                candidate["customer"]["email"]=source_field(stripped,"provided")
            elif standalone and (not demand or COMPANY_SUFFIX.search(stripped)) and len(stripped)<=250:
                candidate["customer"]["company_name"]=source_field(stripped,"provided")
            else:warnings.append("company-mode-needs-explicit-identity")
        elif mode=="company":
            if demand or "raw_message" in labeled or unmatched:
                warnings.append("company-mode-mixed-text")
        elif mode=="auto" and standalone and (not demand or stripped.lower().startswith(("http://","https://")) or EMAIL.fullmatch(stripped) or COMPANY_SUFFIX.search(stripped)):
            if stripped.lower().startswith(("http://","https://")):
                candidate["customer"]["website"]=source_field(stripped,"provided")
            elif EMAIL.fullmatch(stripped):
                candidate["customer"]["email"]=source_field(stripped,"provided")
            elif COMPANY_SUFFIX.search(stripped) and len(stripped)<=250:
                candidate["customer"]["company_name"]=source_field(stripped,"provided")
            else:warnings.append("ambiguous-text-mode")
        elif mode=="inquiry" or demand or "raw_message" in labeled:
            candidate["inquiry"]["raw_message"]=source_field(text,"provided")
        elif not identity or unmatched:
            warnings.append("ambiguous-text-mode")
        if re.search(r"(?im)^\s*(?:from|forwarded message|original message|转发邮件|发件人)\s*[:：-]",text):
            warnings.append("quoted-message-review")
        if candidate["inquiry"].get("raw_message"):
            matches=list(PRODUCT.finditer(text))
            # Do not infer product rows for multiple matches, ambiguous joins or alternative quantities.
            if len(matches)==1 and not re.search(r"\b(?:or|either|instead|not)\b|或者|或是|不是",text,re.I):
                m=matches[0]; brand,model=m.group(2),m.group(3).rstrip(".")
                if re.search(r"[A-Za-z]",model) and re.search(r"\d",model):
                    candidate["inquiry"]["products"]=[{"brand":source_field(brand),"model":source_field(model),"quantity":source_field(int(m.group(1)))}]
                    warnings.append("product-candidate-review")
            elif matches:warnings.append("product-lines-need-mapping")
    # A bad candidate field should not create a partly validated execution plan.
    data=normalize(candidate)
    plan=route(data)
    if warnings:
        plan={**plan,"status":"needs-review","skills":[],"execution":"not-run"}
    return data,{"adapter":"text","warnings":sorted(set(warnings)),"review":"required" if warnings else "source-not-verified","plan":plan}

def save_bundle(path,data,result):
    """Persist the review gate alongside candidate; no overwrite."""
    path=Path(path)
    path.mkdir(parents=False,exist_ok=False,mode=0o700)
    write_new(path/"input.json",data)
    result={**result,"input_sha256":hashlib.sha256((path/"input.json").read_bytes()).hexdigest()}
    write_new(path/"adapter-review.json",result)
    return result

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--kind",choices=["text","json"],required=True)
    p.add_argument("--input",type=Path,help="Read UTF-8 input file; omit to read stdin")
    p.add_argument("--out",type=Path,required=True,help="New bundle directory")
    p.add_argument("--text-mode",choices=["auto","company","inquiry"],default="auto")
    p.add_argument("--request-public-research",action="store_true")
    a=p.parse_args()
    try:
        limit=MAX_JSON if a.kind=="json" else MAX_TEXT
        if a.input:
            with a.input.open(encoding="utf-8",newline="") as f: text=f.read(limit+1)
        else:text=sys.stdin.read(limit+1)
        require(len(text)<=limit,"input length")
        if a.kind=="json":
            require(a.text_mode=="auto" and not a.request_public_research,"JSON options must be in contract")
            data,result=adapt_json(text)
        else:data,result=adapt_text(text,a.text_mode,a.request_public_research)
        result=save_bundle(a.out,data,result)
        print(json.dumps(result,ensure_ascii=False))
        return 0 if result["plan"]["status"]=="planned" else 3
    except Exception as exc:
        print(json.dumps({"status":"invalid","error_type":type(exc).__name__}))
        return 2
if __name__=="__main__":raise SystemExit(main())
