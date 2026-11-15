"""Offline, human-reviewed knowledge value chain pilot. No network or model calls."""
import argparse
import hashlib
import json
import re
import sys
from decimal import Decimal, InvalidOperation
from html.parser import HTMLParser
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET

MAX_BYTES = 2_000_000
MAX_XML = 8_000_000
SUPPORTED = {"txt", "md", "html", "srt", "vtt", "docx", "pptx", "xlsx"}
KNOWLEDGE_CATEGORIES = {"knowledge", "philosophy", "methodology", "framework", "playbook", "case"}
UNRESOLVED_LICENSES = {"unknown", "restricted", "unverified", "未核实", "未知", "待核"}
SIDECAR = {"url", "pdf", "image", "audio", "video"}
ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}\Z")

class GateError(ValueError):
    pass

def need(condition, message):
    if not condition:
        raise GateError(message)

def string(value, name):
    need(isinstance(value, str) and bool(value.strip()), "missing " + name)
    return value.strip()

def identifier(value, name):
    v = string(value, name)
    need(ID.fullmatch(v) is not None, "invalid " + name)
    return v

def digest(data):
    return hashlib.sha256(data).hexdigest()

def canonical(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()

def bounded_file(root, relative):
    p = Path(string(relative, "relative file"))
    need(not p.is_absolute() and ".." not in p.parts, "source outside root")
    cur = root
    for part in p.parts:
        cur = cur / part
        need(not cur.is_symlink(), "symlink excluded")
    need(cur.resolve().is_relative_to(root.resolve()) and cur.is_file(), "missing or outside source")
    need(cur.stat().st_size <= MAX_BYTES, "source too large")
    with cur.open("rb") as f:
        data = f.read(MAX_BYTES + 1)
    need(len(data) <= MAX_BYTES, "source too large")
    return data

class VisibleText(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip = 0
        self.parts = []
    def handle_starttag(self, tag, attrs):
        if tag in {"script", "style", "noscript"}:
            self.skip += 1
        elif not self.skip and tag in {"p", "div", "br", "li", "h1", "h2", "h3", "tr"}:
            self.parts.append("\n")
    def handle_endtag(self, tag):
        if tag in {"script", "style", "noscript"} and self.skip:
            self.skip -= 1
    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)

def office(data, fmt):
    from io import BytesIO
    with ZipFile(BytesIO(data)) as z:
        infos = z.infolist()
        need(len(infos) <= 1000 and sum(i.file_size for i in infos) <= MAX_XML, "office archive too large")
        names = [i.filename for i in infos]
        need(len(names) == len(set(names)), "duplicate archive member")
        need(not any(n.startswith("/") or ".." in Path(n).parts for n in names), "unsafe archive")
        if fmt == "docx":
            chosen = ["word/document.xml"]
        elif fmt == "pptx":
            chosen = sorted((n for n in names if re.fullmatch(r"ppt/slides/slide\d+\.xml", n)), key=lambda n: int(re.search(r"(\d+)\.xml", n)[1]))
        else:
            chosen = (["xl/sharedStrings.xml"] if "xl/sharedStrings.xml" in names else []) + sorted(n for n in names if re.fullmatch(r"xl/worksheets/sheet\d+\.xml", n))
        need(bool(chosen) and all(n in names for n in chosen), "office text unavailable")
        parts = []
        for name in chosen:
            raw = z.read(name)
            xml = raw.decode("utf-8-sig")
            need("<!DOCTYPE" not in xml.upper() and "<!ENTITY" not in xml.upper() and "\x00" not in xml, "unsafe XML")
            node = ET.fromstring(xml)
            # Spreadsheet text only: no formula results, numbers, embedded images or cell mapping.
            parts.extend(t.text for t in node.iter() if t.tag.split("}")[-1] == "t" and t.text)
        return "\n".join(parts)

def extract(data, fmt):
    if fmt in {"docx", "pptx", "xlsx"}:
        return office(data, fmt), "partial", "office text nodes only; no images, formulas, layout or embedded objects"
    text = data.decode("utf-8-sig")
    if fmt == "html":
        parser = VisibleText()
        parser.feed(text)
        return "".join(parser.parts), "partial", "visible HTML text only; no script execution or external resources"
    if fmt in {"srt", "vtt"}:
        lines = [l for l in text.splitlines() if not re.fullmatch(r"\d+", l.strip()) and "-->" not in l and l.strip() != "WEBVTT"]
        return "\n".join(lines), "partial", "caption text only; audio/visual not inspected"
    return text, "read", "UTF-8 text read; factual claims not independently verified"

def intake(root, source):
    sid = identifier(source.get("id"), "source id")
    record = {"id": sid, "format": source.get("format"), "status": "blocked"}
    # Explicit deny-by-default scope. Exclusions happen before opening source bytes.
    if source.get("category") not in KNOWLEDGE_CATEGORIES:
        return {**record, "status": "excluded", "reason": "non-knowledge or unknown classification"}, None
    if source.get("sensitivity") != "non-sensitive" or source.get("read_authorized") is not True:
        return {**record, "reason": "read scope or sensitivity not cleared"}, None
    try:
        fmt = source["format"]
        need(fmt in SUPPORTED | SIDECAR, "unsupported format")
        string(source.get("title"), "source title")
        string(source.get("author"), "source author")
        string(source.get("origin_ref"), "source origin reference")
        string(source.get("version"), "source version")
        need(string(source.get("license"), "source license").lower() not in UNRESOLVED_LICENSES, "unresolved license")
        string(source.get("observed_date"), "source observed date")
        if fmt in SIDECAR:
            need(source.get("sidecar_authorized") is True, "authorized extracted text required")
            data = bounded_file(root, source.get("sidecar"))
            text = data.decode("utf-8-sig")
            status, coverage = "partial", "user/host-supplied text only; original medium not inspected"
        else:
            data = bounded_file(root, source.get("file"))
            text, status, coverage = extract(data, fmt)
        need(bool(text.strip()), "no readable text")
        return {**record, "status": status, "coverage": coverage, "sha256": digest(data),
                "version": source["version"], "license": source["license"],
                "evidence_digest_scope": "sidecar" if fmt in SIDECAR else "source bytes"}, text
    except (GateError, KeyError, TypeError, OSError, UnicodeError, ValueError, ET.ParseError, RuntimeError) as e:
        return {**record, "reason": "read failed: " + type(e).__name__}, None
    except Exception as e:
        # Corrupt ZIP and other parser failures cannot be converted to successful intake.
        return {**record, "reason": "parser failed: " + type(e).__name__}, None

def curate(manifest, records, texts):
    """Human editorial evidence mapping; no automatic semantic equivalence or truth claim."""
    edit = manifest["editorial"]
    need(edit.get("reviewed_by") and edit.get("decision") == "increment", "editorial review and increment required")
    need(edit.get("approval_scope") == "draft-only", "only draft approval accepted")
    for field in ("knowledge_id", "version", "title", "audience", "own_insight", "limitations", "related_asset", "comparison_reason"):
        string(edit.get(field), field)
    claims = edit.get("claims")
    need(isinstance(claims, list) and bool(claims), "evidence claims required")
    by_id = {r["id"]: r for r in records}
    sources = {s["id"]: s for s in manifest["sources"]}
    used = []
    for claim in claims:
        sid = claim.get("source_id")
        need(sid in texts, "claim source not readable")
        source = sources[sid]
        need(source.get("derive_authorized") is True, "derivation not authorized")
        evidence = string(claim.get("evidence"), "claim evidence")
        need(evidence in texts[sid], "evidence not found in readable source")
        statement = string(claim.get("statement"), "claim statement")
        need(claim.get("kind") in {"source_view", "design_inference", "verified_fact"}, "claim kind required")
        # No independent fact verification in this offline run.
        need(claim["kind"] != "verified_fact", "external truth verification unavailable")
        used.append({"statement": statement, "kind": claim["kind"], "source_id": sid,
                     "source_version": by_id[sid]["version"], "source_digest": by_id[sid]["sha256"],
                     "evidence_sha256": digest(evidence.encode())})
    result = {k: edit[k] for k in ("knowledge_id", "version", "title", "audience", "own_insight", "limitations", "related_asset", "comparison_reason")}
    result.update({"claims": used, "build_state": "available-draft", "content_review": "developer/editorial-only",
                   "effect_evidence": "not-run", "authorization": "draft-only", "reviewed_by": edit["reviewed_by"]})
    result["asset_sha256"] = digest(canonical(result))
    return result

def drafts(asset, manifest):
    used = {v["source_id"] for v in asset["claims"]}
    sources = {s["id"]: s for s in manifest["sources"]}
    need(all(sources[s].get("publication_draft_authorized") is True for s in used), "public-content draft scope not authorized")
    # Explicit editorial statements, not verbatim source dumping or model generation.
    title, insight, limit = asset["title"], asset["own_insight"], asset["limitations"]
    points = [c["statement"] for c in asset["claims"]]
    refs = ", ".join(sorted(used))
    note = "\n\n适用边界：" + limit + "\n参考来源：" + refs + "（草稿；发布前人工核验与权利审查）"
    return {
        "wechat": "# " + title + "\n\n面向：" + asset["audience"] + "\n\n" + insight + "\n\n" + "\n".join("- " + x for x in points) + note,
        "xiaohongshu": "# " + title + "\n\n给" + asset["audience"] + "的行动卡片\n\n" + "\n".join(f"卡片 {i+1}｜{x}" for i,x in enumerate(points)) + "\n\n行动提示：" + insight + note,
        "douyin": "# " + title + "\n\n开场：" + insight + "\n\n" + "\n".join(f"镜头 {i+1}｜口播：{x}｜画面：原创文字卡" for i,x in enumerate(points)) + "\n\n结尾：按实际条件核对，不把方法当保证。" + note
    }

def decimal(value, name):
    try:
        need(not isinstance(value, bool), "invalid metric")
        d = Decimal(str(value))
        need(d.is_finite() and 0 <= d <= Decimal("1000000000000") and d.as_tuple().exponent >= -6, "invalid or out-of-range metric " + name)
        return d
    except (InvalidOperation, ValueError):
        raise GateError("invalid metric " + name) from None

def feedback(metrics, mode):
    need(metrics.get("evidence_type") == ("synthetic" if mode == "synthetic" else "owner-reported"), "mixed feedback cohort")
    need(metrics.get("currency") in {"CNY", "USD"}, "currency required")
    keys = ("views", "interactions", "qualified_needs", "paid_orders", "gross_revenue", "refunds", "fees", "other_cost", "hours", "hourly_cost")
    vals = {k: decimal(metrics.get(k), k) for k in keys}
    for k in keys[:4]:
        need(vals[k] == vals[k].to_integral_value(), "count must be integral")
    # A single declared cohort/funnel, not independent arbitrary populations.
    need(vals["paid_orders"] <= vals["qualified_needs"] <= vals["views"] and vals["interactions"] <= vals["views"], "invalid cohort counts")
    need(vals["refunds"] <= vals["gross_revenue"], "refunds exceed revenue")
    need(vals["paid_orders"] > 0 or vals["gross_revenue"] == 0, "revenue without paid orders")
    net = vals["gross_revenue"] - vals["refunds"] - vals["fees"] - vals["other_cost"] - vals["hours"] * vals["hourly_cost"]
    return {"evidence_type": metrics["evidence_type"], "currency": metrics["currency"], "inputs": {k:str(v) for k,v in vals.items()},
            "net_after_time_cost": str(net), "paid_conversion": str(vals["paid_orders"]/vals["qualified_needs"]) if vals["qualified_needs"] else None,
            "decision": "review-reported-evidence" if mode != "synthetic" else "synthetic-only",
            "actual_monetization_verified": False}

def run(manifest, root):
    mode = manifest.get("mode")
    need(mode in {"synthetic", "owner-reported"}, "explicit cohort mode required")
    need(manifest.get("publish") is not True and manifest.get("execute_external") is not True, "external execution prohibited")
    src = manifest.get("sources")
    need(isinstance(src,list) and bool(src), "sources required")
    ids = [identifier(s.get("id"), "source id") for s in src]
    need(len(ids) == len(set(ids)), "duplicate source ID")
    need(all(s.get("synthetic") is (mode == "synthetic") for s in src), "mixed or undeclared source cohort")
    records, texts = [], {}
    for s in src:
        record, text = intake(root,s)
        records.append(record)
        if text is not None:
            texts[record["id"]] = text
    asset = curate(manifest,records,texts)
    content = drafts(asset,manifest)
    used = {c["source_id"] for c in asset["claims"]}
    need(all(s.get("commercial_draft_authorized") is True for s in src if s["id"] in used), "commercial draft scope not authorized")
    product = {"status":"draft", "type":"checklist", "knowledge_id":asset["knowledge_id"], "asset_sha256":asset["asset_sha256"],
               "audience":asset["audience"], "problem":string(manifest["product"].get("problem"),"product problem"),
               "checklist":[{"check":c["statement"],"source_id":c["source_id"]} for c in asset["claims"]],
               "demand_hypothesis":string(manifest["product"].get("demand_hypothesis"),"demand hypothesis"),
               "boundaries":asset["limitations"], "not_for_sale":True}
    report = feedback(manifest["feedback"], mode)
    return {"mode":mode,"intake":records,"knowledge":asset,"content_drafts":content,"product_draft":product,"feedback":report,
            "published":False,"external_actions":False,"release_authorized":False,"independent_review":"not-run",
            "real_source_acceptance":"not-run","commercial_validation":"not-run"}

def check_output(out):
    repo = Path(__file__).resolve().parents[2]
    need(not out.resolve().is_relative_to(repo), "output must be outside engineering repository")
    need(not out.exists() and not out.is_symlink(), "output already exists")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest",type=Path)
    parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args()
    try:
        check_output(args.out)
        path=args.manifest.resolve()
        need(path.stat().st_size <= MAX_BYTES,"manifest too large")
        manifest=json.loads(path.read_text(encoding="utf-8"))
        result=run(manifest,path.parent)
        # Caller chooses a new local output folder; never overwrite existing files.
        args.out.mkdir(parents=False,exist_ok=False)
        (args.out/"report.json").write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        for name,body in result["content_drafts"].items():
            (args.out/(name+".md")).write_text(body+"\n",encoding="utf-8")
        print("Offline draft pipeline completed; no actual monetization or release verified.")
    except (GateError,KeyError,TypeError,ValueError,OSError) as e:
        print("Blocked: "+type(e).__name__,file=sys.stderr)
        return 2
    return 0

if __name__=="__main__":
    raise SystemExit(main())
