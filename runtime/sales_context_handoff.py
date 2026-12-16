"""Offline, synthetic-test reference. Not authentication, retrieval, persistence or execution."""
from hashlib import sha256
from datetime import datetime, timezone

KINDS = {"knowledge", "profile", "policy", "sop", "guide"}
COHORTS = {"synthetic", "live"}
INTENTS = {"interpret", "conversation", "discovery", "follow-up", "objection", "closing", "development", "coaching", "service", "workflow"}
FACT_KINDS = {"relationship", "communication_preference", "customer_report", "business_fact", "commitment", "inference"}
ACCOUNT_ONLY = {"relationship", "communication_preference"}


def _text(x):
    return isinstance(x, str) and bool(x.strip())


def _future(value, now):
    try:
        t = datetime.fromisoformat(value)
        return t.tzinfo is not None and t > now
    except (ValueError, TypeError):
        return False


def handoff(*, scope, intent, contact="unknown", stage=None, trigger=None,
            resources=(), context=(), now):
    """Only exact, already supplied host-vetted excerpts; draft pilot, not policy enforcement.

    Caller may supply synthetic test data only in this reference. No network/read/write.
    `host_verified` represents trusted host evidence, never a customer/model grant.
    Result is a data packet for review, not a model execution or authorization decision.
    """
    out = {"status": "blocked", "resources": [], "context": [], "conflicts": [], "excluded": {}, "external_actions": False}
    def exclude(reason):
        out["excluded"][reason] = out["excluded"].get(reason, 0) + 1
    if intent == "direct":
        out["status"] = "direct-no-extra-context"
        return out
    if (not isinstance(scope, dict) or scope.get("cohort") != "synthetic" or scope.get("host_verified") is not True
            or not all(_text(scope.get(k)) for k in ("enterprise", "customer", "opportunity"))
            or not isinstance(intent, str) or intent not in INTENTS or contact not in ("allow", "hold", "stop", "unknown")
            or not isinstance(now, datetime) or now.tzinfo is None or not isinstance(resources, (list, tuple)) or not isinstance(context, (list, tuple))):
        return out
    if contact != "allow" and intent not in ("interpret", "workflow", "service"):
        out["status"] = "contact-" + contact
        return out
    by_kind = {}
    for r in resources:
        if not isinstance(r, dict) or not isinstance(r.get("kind"), str) or r["kind"] not in KINDS:
            exclude("invalid-resource"); continue
        kind = r["kind"]
        if not all(_text(r.get(k)) for k in ("resource_id", "revision", "content", "sha256")):
            exclude("invalid-resource"); continue
        if r.get("cohort") != scope["cohort"] or r.get("enterprise", "") != (None if kind == "knowledge" else scope["enterprise"]):
            exclude("resource-scope"); continue
        if r.get("intent") not in (None, intent) or r.get("stage") not in (None, stage):
            exclude("not-applicable"); continue
        if kind == "sop" and (not _text(stage) or r.get("stage") != stage):
            exclude("not-applicable"); continue
        if kind in ("guide", "knowledge") and r.get("intent") != intent:
            exclude("not-applicable"); continue
        if kind == "guide" and (contact != "allow" or not _text(stage) or not _text(trigger) or r.get("trigger") != trigger or r.get("stage") != stage):
            exclude("not-applicable"); continue
        # Track conflicting applicable revisions/statuses, even where one is revoked.
        by_kind.setdefault(kind, []).append(r)
    for kind, items in sorted(by_kind.items()):
        identities = {(r["resource_id"], r["revision"], r["sha256"], str(r.get("status"))) for r in items}
        if len(identities) != 1 or len(items) != 1:
            out["conflicts"].append(kind); continue
        r = items[0]
        if (r.get("host_verified") is not True or r.get("status") != "approved" or r.get("rights") != "approved"
                or not _future(r.get("expires_at"), now) or sha256(r["content"].encode()).hexdigest() != r["sha256"]):
            exclude("resource-not-cleared"); continue
        out["resources"].append({k:r[k] for k in ("kind", "resource_id", "revision", "sha256", "content")})
    facts = {}
    for f in context:
        if (not isinstance(f, dict) or f.get("host_verified") is not True or f.get("cohort") != scope["cohort"]
                or f.get("enterprise") != scope["enterprise"] or f.get("customer") != scope["customer"]
                or not isinstance(f.get("kind"), str) or f["kind"] not in FACT_KINDS
                or not all(_text(f.get(k)) for k in ("key", "value", "evidence_ref"))
                or f.get("status") not in ("verified", "customer-reported", "inferred")
                or f.get("sensitivity") != "ordinary" or f.get("relevant") is not True or not _future(f.get("expires_at"), now)):
            exclude("context-not-cleared"); continue
        if f.get("opportunity") != scope["opportunity"]:
            if not ("opportunity" in f and f["opportunity"] is None and f["kind"] in ACCOUNT_ONLY and f.get("status") == "verified"):
                exclude("context-opportunity"); continue
        if (f["kind"] == "inference") != (f["status"] == "inferred"):
            exclude("context-label-conflict"); continue
        facts.setdefault(f["key"], []).append(f)
    for key, items in sorted(facts.items()):
        if len(items) > 1:
            out["conflicts"].append("context:" + key); continue
        f=items[0]
        out["context"].append({k:f[k] for k in ("key", "value", "kind", "status", "evidence_ref")})
    if out["conflicts"]:
        # Conservative pilot: never pass any conflicting packet to a writer.
        out["resources"], out["context"] = [], []
        out["status"] = "conflict"
    else:
        out["status"] = "review-packet" if out["resources"] or out["context"] else "no-cleared-context"
    return out
