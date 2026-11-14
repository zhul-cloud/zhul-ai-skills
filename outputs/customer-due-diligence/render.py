"""Render validated report data; never research, approve, or score customers."""
import argparse
import copy
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from xml.sax.saxutils import escape
from validate import check, CAT, ROOT

LABELS={
 "company_credibility":"公司可信度","website_professionalism":"网站专业度","risk_status":"风险状况",
 "authenticity":"客户真实性","payment_evidence":"客户付款能力","near_term_intent":"近期成交意向","supply_availability":"货源供应能力"}
def validate_report(report):
    from jsonschema import Draft202012Validator
    schema=json.loads((ROOT/"output-schema.json").read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(report)
    check(report)

def prepare(report):
    validate_report(report)
    data=copy.deepcopy(report)
    data["pdf"]={"status":"pending","path":None,"review":None}
    for key,value in {"status":"待生成","filename":None,"review":None}.items():
        data["fields"]["pdf"][key]={"value":value,"status":"未提供","evidence":[],"note":"本次渲染尚未人工复核"}
    validate_report(data)
    return data

def display(value):
    return "—" if value is None else str(value)

def field_text(item):
    refs="、".join(item["evidence"]) or "无"
    return f'{display(item["value"])}（{item["status"]}；依据：{refs}；{item["note"]}）'

def md_text(value):
    return re.sub(r'([\\`*_{}\[\]<>#!|])',r'\\\1',str(value)).replace("\r","").replace("\n"," ")

def blocks(report):
    groups={g["id"]:g for g in CAT["groups"]}
    for section in CAT["sections"]:
        yield ("section",section["title"],None)
        if section["id"] in CAT["route_skips"][report["route"]]:
            yield ("text","本次输入场景不适用，未执行该模块。",None)
            continue
        for gid in section["groups"]:
            group=groups[gid]
            if gid!="summary":
                yield ("heading",group["label"],None)
            yield ("table",["项目","内容 / 状态 / 依据"],[[f["label"],field_text(report["fields"][gid][f["id"]])] for f in group["fields"]])
        card=section.get("scorecard")
        if card:
            yield ("heading","真实性综合评分" if card=="authenticity" else "综合评分",None)
            rows=[]
            for key,weight in CAT["scorecards"][card].items():
                d=report["scores"][card]["dimensions"][key]
                rows.append([LABELS[key],display(d["score"]),str(weight)+"%",d["basis"]+"；证据："+("、".join(d["evidence"]) or "无")])
            rows.append(["综合评分",display(report["scores"][card]["total"]),"100%","依批准政策及证据；未知不计分"])
            yield ("table",["维度","评分","权重","依据"],rows)
    yield ("heading","证据台账",None)
    yield ("table",["ID","来源","日期","主体匹配"],[[e[k] for k in ("id","source","date","entity_match")] for e in report["evidence"]])

def title(report):
    return "客户背调报告｜"+(report["fields"]["basic"]["company"]["value"] or "主体待核实")
def caption(report):
    return ("虚构示例（非真实背调）" if report["synthetic"] else "客户背调资料（事实与证据需复核）")+" · "+report["version"]

def markdown(report):
    validate_report(report)
    lines=["# "+md_text(title(report)),"> "+md_text(caption(report)),""]
    for kind,head,rows in blocks(report):
        if kind=="table":
            lines.extend(["| "+" | ".join(map(md_text,head))+" |","| "+" | ".join(["---"]*len(head))+" |"])
            lines.extend("| "+" | ".join(map(md_text,row))+" |" for row in rows)
        elif kind=="text":lines.append(md_text(head))
        else:lines.append(("## " if kind=="section" else "### ")+md_text(head))
        lines.append("")
    return "\n".join(lines)+"\n"

def pdf(report,path,font_path=None):
    validate_report(report)
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.platypus import SimpleDocTemplate, Paragraph, LongTable, TableStyle, Spacer
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.cidfonts import UnicodeCIDFont
    from reportlab.pdfbase.ttfonts import TTFont
    font="STSong-Light"
    if font_path:
        font="ZHUL-CJK"
        pdfmetrics.registerFont(TTFont(font,str(font_path)))
    else:
        pdfmetrics.registerFont(UnicodeCIDFont(font))
    styles={
        "title":ParagraphStyle("title",fontName=font,fontSize=19,leading=26,textColor=colors.HexColor("#17324d"),spaceAfter=9,wordWrap="CJK"),
        "section":ParagraphStyle("section",fontName=font,fontSize=13,leading=19,textColor=colors.HexColor("#17324d"),spaceBefore=13,spaceAfter=6,keepWithNext=True,wordWrap="CJK"),
        "heading":ParagraphStyle("heading",fontName=font,fontSize=10.5,leading=15,spaceBefore=8,spaceAfter=5,keepWithNext=True,wordWrap="CJK"),
        "body":ParagraphStyle("body",fontName=font,fontSize=9,leading=14,wordWrap="CJK"),
        "header":ParagraphStyle("hdr",fontName=font,fontSize=9,leading=13,textColor=colors.white,wordWrap="CJK")}
    def para(value,style):
        return Paragraph(escape(str(value)).replace("\n","<br/>"),styles[style])
    story=[para(title(report),"title"),para(caption(report),"body"),Spacer(1,10)]
    first=True
    priorities={"立即重点跟进":"#a4262c","正常跟进":"#946200","低优先级":"#666b73","不建议跟进":"#23262a","暂缓最终分级":"#40556a"}
    for kind,head,rows in blocks(report):
        if kind!="table":
            story.append(para(head,"body" if kind=="text" else kind))
            continue
        width=483
        proportions=[.28,.72] if len(head)==2 else ([.20,.16,.14,.50] if head[0]=="维度" else [.11,.51,.16,.22])
        table=LongTable([[para(x,"header") for x in head]]+[[para(x,"body") for x in row] for row in rows],colWidths=[width*x for x in proportions],repeatRows=1,splitByRow=1,splitInRow=1)
        color=priorities.get(report["fields"]["summary"]["priority"]["value"],"#40556a") if first else "#365b75"
        table.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor(color)),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#f1f5f8")]),("VALIGN",(0,0),(-1,-1),"TOP"),("TOPPADDING",(0,0),(-1,-1),6),("BOTTOMPADDING",(0,0),(-1,-1),6),("LINEBELOW",(0,1),(-1,-1),.3,colors.HexColor("#d9e0e6"))]))
        story.extend([table,Spacer(1,6)])
        first=False
    def footer(canvas,doc):
        canvas.setFont(font,8)
        canvas.setFillColor(colors.HexColor("#526577"))
        canvas.drawString(56,30,"ZHUL · 客户背调 · 待人工复核")
        canvas.drawRightString(A4[0]-56,30,str(doc.page))
    SimpleDocTemplate(str(path),pagesize=A4,leftMargin=56,rightMargin=56,topMargin=46,bottomMargin=46,title=title(report),author="ZHUL").build(story,onFirstPage=footer,onLaterPages=footer)

def deliver(report,out,font_path=None):
    data=prepare(report)
    out=Path(out).resolve()
    out.mkdir(parents=True,exist_ok=False)
    name=re.sub(r'[^\w.-]+',"_",data["fields"]["basic"]["company"]["value"] or "主体待核实").strip("._")[:80] or "主体待核实"
    score=data["scores"]["followup"]["total"]
    stem=f'{name}_{datetime.now(timezone.utc):%Y%m%d%H%M%S}_{str(score)+"分" if score is not None else "待评分"}'
    md=out/(stem+".md")
    target=out/(stem+".pdf")
    md.write_text(markdown(data),encoding="utf-8")
    manifest={"status":"blocked","markdown":md.name,"pdf":None,"review":"not-run","source_sha256":hashlib.sha256(json.dumps(report,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()).hexdigest()}
    try:
        pdf(data,target,font_path)
        if not target.is_file() or target.stat().st_size<100:
            raise ValueError("PDF missing or empty")
        manifest.update(status="rendered-unreviewed",pdf=target.name,pdf_sha256=hashlib.sha256(target.read_bytes()).hexdigest())
    except Exception as exc:
        target.unlink(missing_ok=True)
        manifest["error_type"]=type(exc).__name__
    (out/"delivery.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding="utf-8")
    return manifest

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("report",type=Path)
    p.add_argument("--out",required=True,type=Path)
    p.add_argument("--font",type=Path,help="Optional authorized CJK TrueType font")
    a=p.parse_args()
    result=deliver(json.loads(a.report.read_text(encoding="utf-8")),a.out,a.font)
    print(json.dumps(result,ensure_ascii=False))
    raise SystemExit(0 if result["status"]=="rendered-unreviewed" else 2)
