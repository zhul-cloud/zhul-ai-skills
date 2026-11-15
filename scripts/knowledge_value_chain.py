"""Offline K04–K06 candidate. Deterministic assembly, not a model or publisher."""
import argparse
import hashlib
import json
import re
from decimal import Decimal, InvalidOperation
from html.parser import HTMLParser
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET

VERSION = "0.1.0-draft"
MAX_BYTES = 2_000_000
DIRECT = {"txt", "md", "html", "srt", "vtt", "docx"}
SIDECAR = {"url", "pdf", "image", "audio", "video", "pptx", "xlsx"}
ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_-]{0,63}$")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def nonempty(value, field):
    require(isinstance(value, str) and bool(value.strip()), "missing " + field)
    return value.strip()


def digest(data):
    return hashlib.sha256(data).hexdigest()


class VisibleText(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.hidden = 0

    def handle_starttag(self, tag, attrs):
        if tag in {"script", "style", "noscript"}:
            self.hidden += 1

    def handle_endtag(self, tag):
        if tag in {"script", "style", "noscript"} and self.hidden:
            self.hidden -= 1

    def handle_data(self, data):
        if not self.hidden:
            self.parts.append(data)


def read_bytes(base, relative):
    p = Path(nonempty(relative, "source path"))
    require(not p.is_absolute() and ".." not in p.parts, "source path outside scope")
    base = base.resolve()
    current = base
    for part in p.parts:
        current = current / part
        require(not current.is_symlink(), "symlink not allowed")
    p = current.resolve()
    require(p.is_relative_to(base) and p.is_file(), "source not a local file")
    require(p.stat().st_size <= MAX_BYTES, "source too large")
    with p.open("rb") as stream:
        data = stream.read(MAX_BYTES + 1)
    require(len(data) <= MAX_BYTES, "source too large")
    return data


def extract_docx(data):
    from io import BytesIO
    with ZipFile(BytesIO(data)) as archive:
        info = archive.getinfo("word/document.xml")
        require(info.file_size <= MAX_BYTES, "document XML too large")
        xml = archive.read(info)
    xml_text = xml.decode("utf-8-sig")
    require("<!DOCTYPE" not in xml_text.upper() and "<!ENTITY" not in xml_text.upper(),
            "document XML declarations unsupported")
    root = ET.fromstring(xml_text)
    ns = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
    return "\n".join("".join(n.text or "" for n in p.iter(ns + "t"))
                     for p in root.iter(ns + "p"))


def intake(sources, base, mode):
    records, evidence, seen_ids, seen_text = [], {}, set(), {}
    require(isinstance(sources, list) and sources, "sources required")
    for source in sources:
        sid = source.get("id")
        require(isinstance(sid, str) and ID.fullmatch(sid) and sid not in seen_ids,
                "invalid or duplicate source ID")
        seen_ids.add(sid)
        fmt = source.get("format")
        rec = {"id": sid, "format": fmt, "status": "excluded"}
        records.append(rec)
        if source.get("classification") != "knowledge":
            rec["reason"] = "non-knowledge, product, sensitive or unclassified"
            continue
        permitted = source.get("authorization") == "approved-for-draft"
        scope = source.get("scope")
        if not permitted or scope not in {"synthetic", "private", "internal", "public-candidate"}:
            rec["reason"] = "draft processing not authorized"
            continue
        if (mode == "synthetic") != (scope == "synthetic"):
            rec["reason"] = "source scope and mode mismatch"
            continue
        for field in ("title", "author", "origin", "source_date", "access_date", "license", "revision"):
            rec[field] = nonempty(source.get(field), field)
        if rec["license"].lower() in {"unknown", "restricted", "unverified"}:
            rec["reason"] = "license unresolved"
            continue
        rec.update(scope=scope, authorization="approved-for-draft")
        if fmt not in DIRECT | SIDECAR:
            rec.update(status="unsupported", reason="format not implemented")
            continue
        representation = source.get("representation", "direct")
        if fmt in SIDECAR and representation != "user-extracted":
            rec.update(status="unsupported", reason="authorized extraction/transcript required")
            continue
        require(representation in {"direct", "user-extracted"}, "invalid representation")
        require(not ("path" in source and "text" in source), "ambiguous source payload")
        try:
            if "path" in source:
                raw = read_bytes(base, source["path"])
            else:
                raw = nonempty(source.get("text"), "source text").encode("utf-8")
                require(len(raw) <= MAX_BYTES, "source too large")
            if fmt == "docx" and representation == "direct":
                text = extract_docx(raw)
            else:
                text = raw.decode("utf-8-sig")
                if fmt == "html" and representation == "direct":
                    parser = VisibleText()
                    parser.feed(text)
                    text = "\n".join(parser.parts)
            require(bool(text.strip()), "empty extracted text")
        except (OSError, ValueError, UnicodeError, KeyError, ET.ParseError) as exc:
            rec.update(status="unreadable", reason=type(exc).__name__)
            continue
        except Exception as exc:
            # Malformed archives or other parser failures stay explicit; never expose source content.
            rec.update(status="unreadable", reason=type(exc).__name__)
            continue
        sha = digest(raw)
        normalized = digest(" ".join(text.split()).encode("utf-8"))
        coverage = ("supplied representation only" if representation == "user-extracted"
                    else "main document text only" if fmt == "docx"
                    else "visible text only" if fmt == "html" else "supplied text")
        rec.update(status="read", payload_sha256=sha, text_sha256=normalized,
                   representation=representation, coverage=coverage)
        if normalized in seen_text:
            rec.update(status="duplicate", duplicate_of=seen_text[normalized])
        else:
            seen_text[normalized] = sid
        evidence[sid] = text
    return records, evidence


def curate(candidate, records, evidence, mode):
    require(isinstance(candidate, dict), "candidate required")
    kid = candidate.get("id")
    require(isinstance(kid, str) and ID.fullmatch(kid), "invalid knowledge ID")
    disposition = candidate.get("disposition")
    require(disposition in {"increment", "reuse", "conflict", "reject"}, "disposition required")
    result = {"id": kid, "version": nonempty(candidate.get("version"), "version"),
              "title": nonempty(candidate.get("title"), "title"),
              "domain": nonempty(candidate.get("domain"), "domain"),
              "type": nonempty(candidate.get("type"), "type"),
              "disposition": disposition,
              "scope": nonempty(candidate.get("scope"), "applicability"),
              "limitations": nonempty(candidate.get("limitations"), "limitations"),
              "maintenance_owner": nonempty(candidate.get("maintenance_owner"), "maintenance owner"),
              "related_assets": candidate.get("related_assets", []),
              "comparison_rationale": nonempty(candidate.get("comparison_rationale"), "comparison rationale"),
              "build": "available-draft", "content_review": "unreviewed",
              "independent_effect": "not-run", "authorization": "unknown",
              "source_fidelity": "excerpt-match-only", "claims": []}
    require(isinstance(result["related_assets"], list), "related assets must be a list")
    for claim in candidate.get("claims", []):
        sid = claim.get("source_id")
        require(sid in evidence, "claim source excluded, unreadable or absent")
        excerpt = nonempty(claim.get("excerpt"), "evidence excerpt")
        require(excerpt in evidence[sid], "excerpt not found in source")
        kind = claim.get("kind")
        require(kind in {"source-observation", "editor-inference", "original-view"}, "claim kind required")
        result["claims"].append({"source_id": sid, "kind": kind,
                                 "statement": nonempty(claim.get("statement"), "statement"),
                                 "excerpt_sha256": digest(excerpt.encode("utf-8")),
                                 "locator": nonempty(claim.get("locator"), "locator")})
    require(bool(result["claims"]), "claims required")
    # A reviewer statement is an input assertion, not independent verification.
    r = candidate.get("review", {})
    require(isinstance(r, dict), "review must be a record")
    approved = r.get("decision") == "approve-draft" and r.get("sensitive_data_checked") is True
    referenced = {c["source_id"] for c in result["claims"]}
    scopes = {s["scope"] for s in records if s["id"] in referenced}
    result["source_scopes"] = sorted(scopes)
    result["draft_gate"] = "ready" if approved and disposition in {"reuse", "increment"} else "blocked"
    if approved:
        result["review_assertion"] = {"reviewer": nonempty(r.get("reviewer"), "reviewer"),
                                      "date": nonempty(r.get("date"), "review date"),
                                      "decision": "approve-draft", "mode": mode}
        result["authorization"] = "proposed"  # no production or publication approval
    return result


def drafts(asset, candidate):
    if asset["draft_gate"] != "ready":
        return {"status": "blocked", "reason": "candidate disposition/review gate"}
    audience = nonempty(candidate.get("audience"), "audience")
    language = candidate.get("language", "zh")
    require(language in {"zh", "en"}, "language must be zh or en")
    viewpoint = nonempty(candidate.get("original_viewpoint"), "original viewpoint")
    steps = candidate.get("actions")
    require(isinstance(steps, list) and steps, "reviewed actions required")
    steps = [nonempty(s, "action") for s in steps]
    facts = [c["statement"] for c in asset["claims"]]
    source_ids = sorted({c["source_id"] for c in asset["claims"]})
    shared = {"knowledge_id": asset["id"], "knowledge_version": asset["version"],
              "audience": audience, "source_ids": source_ids, "claims": asset["claims"],
              "scope": asset["scope"], "limitations": asset["limitations"],
              "publication": "not-authorized", "status": "draft"}
    bullets = "\n".join("- " + s for s in steps)
    points = "\n".join("- " + s for s in facts)
    title = asset["title"]
    zh = language == "zh"
    ref_line = ", ".join(source_ids)
    footer = "\n\n## " + ("来源与适用边界" if zh else "Sources and limits") + "\n" + ref_line + "\n" + asset["scope"] + "\n" + asset["limitations"]
    return {"status": "draft", "shared": shared,
            "wechat_article": "# " + title + "\n\n" + viewpoint + "\n\n## " + ("证据关联观点" if zh else "Evidence-linked points") + "\n" + points + "\n\n## " + ("行动清单" if zh else "Actions") + "\n" + bullets + footer,
            "xiaohongshu_cards": {"cover": title, "cards": [viewpoint] + facts + steps,
                                  "source_ids": source_ids, "limitations": asset["limitations"]},
            "douyin_script": {"hook": title, "voiceover": [viewpoint] + facts + steps,
                              "closing": "使用前请核对适用范围和限制。" if zh else "Review the scope and limitations before applying.",
                              "source_ids": source_ids, "limitations": asset["limitations"]},
            "knowledge_product": {"type": "checklist", "title": title + (" · 实践清单" if zh else " · practice checklist"),
                                  "items": [{"action": s, "checked": False} for s in steps],
                                  "source_ids": source_ids, "version": asset["version"],
                                  "scope": asset["scope"], "limitations": asset["limitations"]},
            "editorial_gate": ["verify facts and source fidelity", "review originality and rights",
                               "verify audience/channel rules and accessibility", "human approval before publication"]}


def amount(value, field):
    require(not isinstance(value, bool) and isinstance(value, (int, str)), "decimal string/integer required: " + field)
    try:
        v = Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError("invalid numeric field: " + field) from exc
    require(v.is_finite() and v >= 0 and v <= Decimal("1000000000000"), "out of range: " + field)
    return v


def assess_feedback(feedback, mode, ready):
    if feedback is None or not ready:
        return {"status": "not-run", "real_monetization_verified": False}
    require(isinstance(feedback, dict), "feedback record required")
    kind = feedback.get("kind")
    require(kind == ("synthetic" if mode == "synthetic" else "observed-unverified"),
            "feedback cohort mismatch")
    currency = nonempty(feedback.get("currency"), "currency")
    require(bool(re.fullmatch(r"[A-Z]{3}", currency)), "invalid currency format")
    counts = {}
    for key in ("exposures", "qualified_interest", "paid_orders"):
        v = feedback.get(key)
        require(type(v) is int and 0 <= v <= 10**12, "invalid " + key)
        counts[key] = v
    require(counts["paid_orders"] <= counts["qualified_interest"] <= counts["exposures"],
            "funnel counts must represent unique nested cohort")
    values = {k: amount(feedback.get(k), k) for k in
              ("revenue", "refunds", "cash_cost", "hours", "hourly_cost")}
    require(values["refunds"] <= values["revenue"], "refunds exceed revenue in cohort")
    labor = values["hours"] * values["hourly_cost"]
    net = values["revenue"] - values["refunds"] - values["cash_cost"] - labor
    return {"status": "synthetic-calculation" if mode == "synthetic" else "observed-data-unverified",
            "kind": kind, "currency": currency, "counts": counts,
            "window": nonempty(feedback.get("window"), "window"),
            "evidence": nonempty(feedback.get("evidence"), "evidence reference"),
            "amounts": {k: str(v) for k, v in values.items()},
            "labor_cost": str(labor), "net_after_labor": str(net),
            "interest_rate": str(Decimal(counts["qualified_interest"]) / counts["exposures"]) if counts["exposures"] else None,
            "paid_rate": str(Decimal(counts["paid_orders"]) / counts["qualified_interest"]) if counts["qualified_interest"] else None,
            "real_monetization_verified": False,
            "next": "independent reconciliation of actual receipts/refunds/costs and owner decision"}


def run(manifest, base, mode):
    require(mode in {"synthetic", "local-preview"}, "invalid mode")
    require(manifest.get("mode") == mode, "manifest mode mismatch")
    records, evidence = intake(manifest.get("sources"), Path(base), mode)
    candidate = manifest.get("candidate")
    asset = curate(candidate, records, evidence, mode)
    outputs = drafts(asset, candidate)
    feedback = assess_feedback(manifest.get("feedback"), mode, outputs["status"] == "draft")
    return {"schema": VERSION, "mode": mode, "source_records": records,
            "knowledge_candidate": asset, "content": outputs, "feedback": feedback,
            "gates": {"K03": "open-external-source-and-owner-review",
                      "K04": "intake-candidate", "K05": "deterministic-draft-only",
                      "K06": "calculation-only", "independent_review": "not-run",
                      "real_model": "not-run", "publication": "not-authorized", "release": "not-authorized"}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--mode", choices=["synthetic", "local-preview"], required=True)
    args = parser.parse_args()
    try:
        root = Path(__file__).resolve().parents[1]
        require(not args.out.resolve().is_relative_to(root), "output must be outside engineering repo")
        require(not args.out.exists() and not args.out.is_symlink(), "output already exists")
        raw = read_bytes(args.manifest.parent, args.manifest.name)
        data = json.loads(raw)
        result = run(data, args.manifest.parent, args.mode)
        # Exclusive creation, never overwrite; no external writes other than this local artifact.
        with args.out.open("x", encoding="utf-8") as stream:
            json.dump(result, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
        print("Draft pipeline finished; publication, independent validation and release remain blocked.")
    except (ValueError, OSError, TypeError, KeyError, AttributeError) as exc:
        parser.exit(2, "Pipeline stopped: " + type(exc).__name__ + "\n")


if __name__ == "__main__":
    main()
