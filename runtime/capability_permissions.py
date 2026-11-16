"""Pure reference decision; caller declarations, not an authorization enforcement service."""
LEVELS = {"analyze": "L0", "public_search": "L1", "public_read": "L1",
          "private_read": "L1", "workspace_write": "L2", "tool_execute": "L2",
          "external_write": "L3", "send": "L3", "publish": "L3", "transact": "L3"}
SALES_PRACTICE = frozenset({"analyze", "public_search", "public_read"})


def decide(*, lifecycle, mode, operation, app_allowed, selected=False,
           draft_consent=False, task_scope=False, explicit_grant=False,
           host_confirmed=False, public_input=False, relevant=False,
           revoked=False, production_approved=False,
           app_modes=("sandbox", "practice")):
    """Return a stable decision from independently checked facts; never call a tool."""
    if lifecycle not in ("draft", "verified", "released") or mode not in ("sandbox", "practice", "production"):
        return "invalid-context"
    if selected is not True or (lifecycle == "draft" and draft_consent is not True):
        return "activation-required"
    if revoked is not False:
        return "revoked"
    if mode == "production" and (lifecycle != "released" or production_approved is not True):
        return "production-blocked"
    if mode not in app_modes:
        return "mode-denied"
    if operation not in LEVELS or operation not in app_allowed:
        return "application-denied"
    if task_scope is not True or relevant is not True:
        return "scope-required"
    if operation == "analyze":
        return "allow"
    if mode == "sandbox":
        return "sandbox-denied"
    if host_confirmed is not True:
        return "host-not-confirmed"
    if operation in ("public_search", "public_read"):
        if public_input is not True:
            return "egress-denied"
        if lifecycle == "draft" and explicit_grant is not True:
            return "grant-required"
        # For verified/released, task_scope is the user's actual relevant research request.
        return "allow"
    if explicit_grant is not True:
        return "grant-required"
    return "allow"
