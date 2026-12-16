"""Offline metadata selection reference; NOT a loader, auth service, or Skill executor."""
import re

FOUWELL_NAVIGATION_STAGES = frozenset(f"{group}{n}" for group in "DSFAG" for n in range(1, 8))
SPECIALISTS = {
    "interpret": "customer-message-analysis",
    "conversation": "sales-conversation",
    "discovery": "sales-discovery",
    "follow-up": "sales-follow-up",
    "objection": "objection-handling",
    "closing": "deal-closing",
    "development": "customer-development",
    "coaching": "sales-coaching",
    "service": None,
    "workflow": None,
}
KINDS = ("knowledge", "profile", "policy", "sop", "guide")


def plan(*, intent, enterprise=None, stage=None, stage_catalog=None,
         guide_trigger=None, resources=(), contact="unknown"):
    """Caller classifies intent and checks scope/permission/effective source applicability.
    Descriptors are declarations, never authentication or a grant. Output IDs only.
    """
    if intent == "direct":
        return {"status": "direct", "specialist": None, "selected": {},
                "missing": [], "conflicts": []}
    if contact not in ("allow", "hold", "stop", "unknown") or intent not in SPECIALISTS:
        return {"status": "needs-input", "specialist": None, "selected": {},
                "missing": [], "conflicts": []}
    if contact != "allow" and intent not in ("interpret", "service", "workflow"):
        return {"status": contact, "specialist": None, "selected": {},
                "missing": [], "conflicts": []}
    if (enterprise is not None and (not isinstance(enterprise, str) or not enterprise.strip())
            or stage is not None and (not isinstance(stage, str) or not stage.strip()
                                      or stage_catalog is not None and stage not in stage_catalog)):
        return {"status": "needs-input", "specialist": None, "selected": {},
                "missing": [], "conflicts": []}
    requested = ("knowledge",) if enterprise is None else (
        "knowledge", "profile", "policy", "sop")
    if enterprise is not None and isinstance(guide_trigger, str) and guide_trigger.strip():
        requested += ("guide",)
    selected, missing, conflicts = {}, [], []
    for kind in requested:
        candidates = []
        for item in resources:
            if not isinstance(item, dict) or item.get("kind") != kind:
                continue
            expected_scope = None if kind == "knowledge" else enterprise
            if item.get("enterprise", "") != expected_scope:
                continue
            if item.get("status") != "approved":
                continue
            if not all(isinstance(item.get(k), str) and item[k].strip()
                       for k in ("resource_id", "revision", "sha256")):
                continue
            if not re.fullmatch(r"[0-9a-f]{64}", item["sha256"]):
                continue
            if kind in ("knowledge", "guide") and item.get("intent") != intent:
                continue
            if kind == "sop" and (stage is None or item.get("stage") != stage):
                continue
            if kind == "guide" and (item.get("stage") not in (None, stage)
                                    or item.get("trigger") != guide_trigger):
                continue
            if kind in ("profile", "policy") and item.get("stage") not in (None, stage):
                continue
            if kind in ("profile", "policy") and item.get("intent") not in (None, intent):
                continue
            ref = (item["resource_id"], item["revision"], item["sha256"])
            if ref not in candidates:
                candidates.append(ref)
        if len(candidates) == 1:
            rid, revision, digest = candidates[0]
            selected[kind] = {"resource_id": rid, "revision": revision, "sha256": digest}
        elif candidates:
            conflicts.append(kind)
        else:
            missing.append(kind)
    return {"status": "conflict" if conflicts else "partial" if missing else "planned",
            "specialist": SPECIALISTS[intent], "selected": selected,
            "missing": missing, "conflicts": conflicts}
