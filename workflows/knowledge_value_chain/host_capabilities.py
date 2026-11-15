"""Offline native host capability routing; declarations are not authorization or execution."""
import argparse
import json

SCRIPT_HOSTS = ("codex-local", "codex-cloud", "claude-code-local", "workbuddy-local", "chatgpt-work")
POLICY = {
    "chatgpt-chat": ("browser",),
    "chatgpt-work": ("browser", "script"),
    "codex-local": ("script", "browser"),
    "codex-cloud": ("script", "browser"),
    "claude-code-local": ("script", "browser"),
    "workbuddy-local": ("script", "browser"),
}
STATES = ("unknown", "unavailable", "denied", "confirmed")

def route(*, host, allow_draft=False, public_scope=False, non_sensitive=False,
          source_permission="unknown", browser="unknown", shell="unknown",
          python="unknown", checkout="unknown", network="unknown", egress="unknown",
          previous="not-attempted", supplied_text=False):
    """Plan one attempt; not an entitlement detector, dispatcher or permission grant."""
    result = {"host":host, "route":"stop", "status":"blocked", "reason":None,
              "execution":"not-run", "authorization_verified":False}
    def finish(status, route_name, reason):
        result.update(status=status,route=route_name,reason=reason)
        return result
    if host not in POLICY or any(v not in STATES for v in
            (source_permission,browser,shell,python,checkout,network,egress)):
        return finish("blocked","stop","unknown host or capability declaration")
    if allow_draft is not True or non_sensitive is not True:
        return finish("blocked","stop","explicit Draft and non-sensitive scope required")
    if source_permission != "confirmed":
        return finish("blocked","stop","source permission unconfirmed or denied")
    if previous != "not-attempted":
        return finish("blocked","stop","prior attempt exists; no automatic retry or alternate path")
    if supplied_text is True:
        return finish("planned","provided-text","actual user-supplied authorized text only")
    if public_scope is not True:
        return finish("blocked","stop","public source scope required")
    # Explicit denials are not opportunities to evade host restrictions.
    if "denied" in (browser,shell,python,checkout,network,egress):
        return finish("blocked","stop","host denial; do not switch tools")
    for candidate in POLICY[host]:
        if candidate == "script" and host in SCRIPT_HOSTS and all(v=="confirmed" for v in
                (shell,python,checkout,network,egress)):
            return finish("planned","script","fixed WeChat tool; validate URL and invocation separately")
        if candidate == "browser" and browser=="confirmed" and egress=="confirmed":
            return finish("planned","browser","native read only; record actual visible coverage; no adapter claim")
    return finish("needs-input","stop","capabilities not confirmed; request authorized supplied material")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--host",required=True,choices=tuple(POLICY))
    for key in ("allow-draft","public-scope","non-sensitive","supplied-text"):
        p.add_argument("--"+key,action="store_true")
    for key in ("source-permission","browser","shell","python","checkout","network","egress"):
        p.add_argument("--"+key,choices=STATES,default="unknown")
    p.add_argument("--previous",choices=("not-attempted","blocked","failed","partial"),default="not-attempted")
    result=route(**vars(p.parse_args()))
    print(json.dumps(result,ensure_ascii=False))
    return 0 if result["status"]=="planned" else 2
if __name__=="__main__":
    raise SystemExit(main())
