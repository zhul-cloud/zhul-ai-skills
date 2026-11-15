"""Stateless, offline reference route planner; never invokes skills or sources."""
import argparse
import hashlib
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
APP = "knowledge-assistant"
INTENTS = ("learn", "collect", "evaluate", "compare", "distill", "review",
           "register", "content-handoff", "stop", "other")
REVIEW_SCOPE = ("personal", "internal", "shared", "public-draft", "commercial-draft")
REF = re.compile(r"[A-Za-z0-9_-]{1,64}@[0-9]+\.[0-9]+\.[0-9]+#[a-f0-9]{64}\Z")
ID = re.compile(r"[A-Za-z0-9_-]{1,64}\Z")
ENUMS = {
    "source_status": ("unknown", "link-only", "unreadable", "provided", "partial"),
    "category": ("unknown", "knowledge", "product", "sensitive"),
    "read_scope": ("unknown", "confirmed", "denied"),
    "derive_scope": ("unknown", "confirmed", "denied"),
    "value": ("unknown", "advance", "skip", "reuse", "blocked"),
    "comparison": ("unknown", "reuse", "increment", "conflict", "reject"),
    "target_scope": ("unknown",) + REVIEW_SCOPE,
    "review": ("unknown", "self", "independent-reported", "failed"),
    "approval": ("unknown", "owner-reported", "denied"),
    "catalog": ("unknown", "provided"),
    "public_draft_scope": ("unknown", "confirmed", "denied"),
    "commercial_draft_scope": ("unknown", "confirmed", "denied"),
}
KEYS = ("collector", "evaluator", "analyzer", "distiller", "reviewer", "publisher")

def blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()

def make_plan(*, app, allow_draft, intent, candidate_ref=None, reviewed_ref=None,
              approved_ref=None, reviewed_scope="unknown", approved_scope="unknown",
              task_id="current", **state):
    """Claims supplied by a trusted local operator, NOT evidence or permission."""
    def result(status, reason, role=None):
        return {"app": APP, "version": "0.1.0", "task_id": task_id,
                "status": status, "reason": reason,
                "selected_skills": ["knowledge-" + role] if role else [],
                "execution": "not-run", "actual_load": "not-run",
                "authorization_verified": False, "review_verified": False,
                "registration_executed": False, "external_actions": False}
    if app != APP or allow_draft is not True:
        return result("inactive", "Explicit exact app and Draft consent required")
    if not isinstance(task_id, str) or not ID.fullmatch(task_id):
        raise ValueError("opaque task ID required")
    if intent not in INTENTS or set(state) - set(ENUMS):
        raise ValueError("unsupported intent or field")
    if reviewed_scope not in ("unknown",) + REVIEW_SCOPE or approved_scope not in ("unknown",) + REVIEW_SCOPE:
        raise ValueError("unsupported review/approval scope")
    v = {k: state.get(k, "unknown") for k in ENUMS}
    for k, choices in ENUMS.items():
        if v[k] not in choices:
            raise ValueError("unsupported " + k)
    for value in (candidate_ref, reviewed_ref, approved_ref):
        if value is not None and (not isinstance(value, str) or not REF.fullmatch(value)):
            raise ValueError("opaque ID@version#sha256 required")
    if intent == "stop":
        return result("stopped", "No further action")
    if intent == "other":
        return result("out-of-scope", "No knowledge skill selected")
    if v["category"] in ("product", "sensitive") or v["read_scope"] == "denied":
        return result("blocked", "ERP/sensitive or denied material excluded")
    if intent == "collect":
        return result("planned", "Check source, scope, actual coverage or supplied-text fallback; no retrieval", "collector")
    if v["category"] != "knowledge" or v["read_scope"] != "confirmed":
        return result("needs-input", "Confirm non-sensitive knowledge and permitted read scope")
    if v["source_status"] not in ("provided", "partial"):
        return result("needs-input", "Provide lawful readable text or excerpt; no live access")
    if intent == "learn":
        return result("planned", "Direct learning from provided coverage only")
    if intent == "evaluate":
        return result("planned", "Assess value and limitations within read scope only; no derivation or permission grant", "evaluator")
    if v["derive_scope"] == "denied":
        return result("blocked", "Derivative scope denied")
    if v["derive_scope"] != "confirmed":
        return result("needs-input", "Confirm applicable derivative scope before this mode")
    if intent == "compare":
        return result("planned", "Compare only actual fixed evidence; unknown if not supplied", "analyzer")
    if v["value"] in ("skip", "blocked") or v["comparison"] == "reject":
        return result("blocked", "Candidate not proceeding")
    if v["comparison"] == "conflict" and intent != "review":
        return result("blocked", "Resolve conflicting authority or claims first")
    if intent == "distill":
        if v["comparison"] == "reuse":
            return result("reuse-reference", "Suggest existing reference; no duplicate candidate")
        if v["value"] == "unknown":
            return result("planned", "Assess value before distillation", "evaluator")
        if v["comparison"] == "unknown" or v["value"] == "reuse":
            return result("planned", "Reconcile actual comparison before distillation", "analyzer")
        if v["value"] != "advance" or v["comparison"] != "increment":
            return result("needs-input", "Evidence of value and increment needed")
        return result("planned", "Draft only; source semantics and rights need review", "distiller")
    if not candidate_ref:
        return result("needs-input", "Fixed candidate reference needed")
    if intent == "review":
        return result("planned", "Review fixed candidate; independent evidence cannot be inferred", "reviewer")
    if v["target_scope"] == "unknown":
        return result("needs-input", "Specify intended registration or draft use")
    if v["value"] != "advance" or v["comparison"] not in ("increment", "reuse"):
        return result("needs-input", "Recheck value and comparison before further planning")
    if v["review"] == "failed" or v["approval"] == "denied":
        return result("blocked", "Failed review or denied approval")
    if v["review"] != "independent-reported" or v["approval"] != "owner-reported":
        return result("needs-input", "Independent review and owner approval evidence needed; self-review insufficient")
    if reviewed_ref != candidate_ref or approved_ref != candidate_ref:
        return result("blocked", "Review/approval revision mismatch")
    if reviewed_scope != v["target_scope"] or approved_scope != v["target_scope"]:
        return result("blocked", "Review/approval use mismatch")
    if intent == "register":
        if v["target_scope"] not in ("personal", "internal", "shared"):
            return result("blocked", "Registration scope distinct from content draft")
        if v["catalog"] != "provided":
            return result("needs-input", "Actual current catalog needed")
        return result("planned", "Propose registration or reuse only after host independently checks declarations; no write", "publisher")
    if intent == "content-handoff":
        if v["target_scope"] not in ("public-draft", "commercial-draft"):
            return result("blocked", "No public/commercial draft scope")
        if v["public_draft_scope"] != "confirmed":
            return result("needs-input", "Separate public-content draft rights needed")
        if v["target_scope"] == "commercial-draft" and v["commercial_draft_scope"] != "confirmed":
            return result("needs-input", "Separate commercial draft rights needed")
        return result("planned", "Prepare minimal handoff proposal after actual rights verification; K05 not executed")
    raise ValueError("unhandled intent")

def render_scaffold(plan):
    if plan["status"] != "planned":
        raise ValueError("only planned rounds have a scaffold")
    # Fixed allowlist; do not load paths provided by caller or reference text.
    manifest = json.loads((HERE / "asset-pins.json").read_text(encoding="utf-8"))
    if manifest["application"] != APP or manifest["version"] != "0.1.0":
        raise ValueError("unexpected pin manifest")
    records = {p["name"]: p for p in manifest["skills"]}
    selected = plan["selected_skills"]
    if len(selected) > 1 or any(s not in {"knowledge-" + k for k in KEYS} for s in selected):
        raise ValueError("unsupported selection")
    parts = [(HERE / "mvp-instructions.md").read_text(encoding="utf-8"),
             "\n--- Proposed plan; not actual evidence or permission ---\n" + json.dumps(plan, ensure_ascii=False)]
    for name in selected:
        pin = records[name]
        expected = "skills/domain/" + name + "/SKILL.md"
        if pin["path"] != expected or pin["version"] != "0.1.0":
            raise ValueError("unexpected pin")
        data = (ROOT / expected).read_bytes()
        if blob(data) != pin["blob"]:
            raise ValueError("skill blob mismatch")
        parts += ["\n--- Selected reference for manual host; not proof of actual load ---", data.decode("utf-8")]
    return "\n".join(parts)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--app", required=True)
    p.add_argument("--allow-draft", action="store_true")
    p.add_argument("--intent", required=True, choices=INTENTS)
    p.add_argument("--task-id", default="current")
    p.add_argument("--prompt", action="store_true")
    for k, choices in ENUMS.items():
        p.add_argument("--" + k.replace("_", "-"), choices=choices, default="unknown")
    for k in ("candidate-ref", "reviewed-ref", "approved-ref"):
        p.add_argument("--" + k)
    for k in ("reviewed-scope", "approved-scope"):
        p.add_argument("--" + k, choices=("unknown",) + REVIEW_SCOPE, default="unknown")
    args = vars(p.parse_args())
    prompt = args.pop("prompt")
    try:
        plan = make_plan(**args)
        print(render_scaffold(plan) if prompt else json.dumps(plan, ensure_ascii=False, indent=2))
    except (ValueError, KeyError, OSError) as exc:
        p.error(str(exc))

if __name__ == "__main__":
    main()
