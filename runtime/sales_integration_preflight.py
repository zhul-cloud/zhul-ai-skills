"""Synthetic integration preflight only; no model, actual auth, I/O or persistence."""
from runtime.sales_context_handoff import handoff
from runtime.sales_knowledge_plan import KINDS, SPECIALISTS, plan


def preflight(*, scope, intent, contact="unknown", stage=None, stage_catalog=(),
              trigger=None, requested_kinds=(), resources=(), context=(), now):
    """Compare exact cleared excerpts against existing plan; no implicit retrieval.

    Caller supplies synthetic scope and task declarations, not proof of permission.
    Results are review-only and never establish business facts or execute a skill.
    """
    def stopped(status, missing=()):
        return dict(status=status, specialist=None, missing=list(missing),
                    resources=[], context=[], external_actions=False, model_called=False)

    if (not isinstance(scope, dict) or scope.get("cohort") != "synthetic"
            or scope.get("host_verified") is not True or scope.get("task_authorized") is not True
            or not all(isinstance(scope.get(k), str) and scope[k].strip()
                       for k in ("enterprise", "customer", "opportunity"))):
        return stopped("blocked")
    if intent == "direct":
        return stopped("direct-no-extra-context")
    if (not isinstance(intent, str) or intent not in SPECIALISTS
            or contact not in ("allow", "hold", "stop", "unknown")
            or not isinstance(stage_catalog, (list, tuple, set, frozenset))
            or stage is not None and (not isinstance(stage, str) or stage not in stage_catalog)
            or not isinstance(requested_kinds, (list, tuple))
            or any(not isinstance(k, str) or k not in KINDS for k in requested_kinds)
            or not isinstance(resources, (list, tuple)) or not isinstance(context, (list, tuple))):
        return stopped("needs-input")
    # Never pass unnecessary resources even if approved; one kind per relevant task slice.
    candidates = [r for r in resources if isinstance(r, dict) and r.get("kind") in requested_kinds]
    packet = handoff(scope=scope, intent=intent, contact=contact, stage=stage, trigger=trigger,
                     resources=candidates, context=context, now=now)
    if packet["status"] not in ("review-packet", "no-cleared-context"):
        return stopped(packet["status"])
    cleared = {(r["kind"], r["resource_id"], r["revision"], r["sha256"]) for r in packet["resources"]}
    keys = ("kind", "resource_id", "revision", "sha256")
    metadata = [r for r in candidates if all(isinstance(r.get(k), str) for k in keys)
                and tuple(r[k] for k in keys) in cleared]
    route = plan(intent=intent, enterprise=scope["enterprise"], stage=stage,
                 stage_catalog=stage_catalog, guide_trigger=trigger, resources=metadata, contact=contact)
    if route["status"] not in ("planned", "partial"):
        return stopped(route["status"])
    selected = {(kind, x["resource_id"], x["revision"], x["sha256"]) for kind,x in route["selected"].items()}
    if selected != cleared:
        return stopped("reference-disagreement")
    missing = [k for k in KINDS if k in requested_kinds and k not in route["selected"]]
    return dict(status="review-only-partial" if missing else "review-only-ready",
                specialist=route["specialist"], missing=missing,
                resources=packet["resources"], context=packet["context"],
                external_actions=False, model_called=False)
