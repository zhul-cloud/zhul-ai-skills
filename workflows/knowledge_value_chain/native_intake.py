"""Draft native host integration: one fixed WeChat tool, no MCP or model runner."""
from pathlib import Path
import argparse
import json
import subprocess
import sys
import bridge
from host_capabilities import SCRIPT_HOSTS

ROOT = Path(__file__).resolve().parents[2]
ENTRY = "workflows/knowledge_value_chain/online_intake.py"
TOOL_ID = "wechat.article.capture"
CANDIDATE = "workflows/knowledge_value_chain/wechat_adopt_tool.py"
IMPLEMENTATIONS = {"zhul-adapt": ENTRY, "upstream-tool-candidate": CANDIDATE}
DEADLINE = 30

def tool():
    data = bridge.json_load((ROOT / "workflows/knowledge_value_chain/native-tools.json").read_bytes())
    expected = {"id": TOOL_ID, "version": "0.1.0", "hosts": list(SCRIPT_HOSTS),
                "entrypoint": ENTRY, "network": "explicit-single-public-https",
                "host_allowlist": ["mp.weixin.qq.com"], "timeout_seconds": DEADLINE,
                "result_contract": "workflows/knowledge_value_chain/source-record-schema.json",
                "side_effects": ["private-capture-directory"], "fallback": "authorized-supplied-text",
                "availability": "requires-host-permissions",
                "implementation_candidates": IMPLEMENTATIONS}
    bridge.need(data == {"schema_version":"0.1.0","status":"draft","tools":[expected]},
                "unrecognized tool manifest")
    return expected

def invoke(*, url, source_id, out, host, allow_draft=False, authorize_network=False,
           confirm_public_scope=False, confirm_egress_review=False,
           confirm_knowledge_non_sensitive=False, confirm_native_capabilities=False, runner=None,
           implementation="zhul-adapt", upstream_script=None, confirm_implementation_review=False):
    """Host-supplied declarations are not authenticated grants; actual sandbox governs access."""
    result = {"tool": TOOL_ID, "status": "blocked", "invocation_attempted": False,
              "capture_validated": False, "plan": None, "reason": None,
              "model_execution": "not-run", "registration_executed": False, "published": False}
    def stop(reason, status="blocked"):
        result.update(reason=reason, status=status)
        return result
    try:
        spec = tool()
        bridge.need(implementation in IMPLEMENTATIONS, "unknown implementation")
        result["implementation"] = implementation
        bridge.need(host in spec["hosts"] and allow_draft is True and authorize_network is True
                    and confirm_public_scope is True and confirm_egress_review is True
                    and confirm_knowledge_non_sensitive is True
                    and confirm_native_capabilities is True,
                    "explicit Draft, host, source and reviewed-egress declarations required")
        bridge.need(isinstance(source_id,str) and bridge.intake.SOURCE_ID.fullmatch(source_id),
                    "invalid source ID")
        domain, path = bridge.intake.normalize(url, set(spec["host_allowlist"]))
        bridge.need(domain == bridge.intake.WECHAT_HOST and bridge.intake.WECHAT_PATH.fullmatch(path),
                    "only WeChat short article URLs")
        if implementation == "upstream-tool-candidate":
            bridge.need(confirm_implementation_review is True and upstream_script is not None,
                        "explicit candidate review and pinned dependency required")
            upstream_script = Path(upstream_script)
            bridge.need(upstream_script.is_absolute() and not upstream_script.is_symlink()
                        and upstream_script.is_file() and not upstream_script.resolve().is_relative_to(ROOT),
                        "external pinned script required")
        else:
            bridge.need(upstream_script is None and confirm_implementation_review is False,
                        "unexpected candidate arguments")
        out = Path(out)
        bridge.pipeline.check_output(out)
        bridge.need(out.parent.is_dir() and not out.parent.is_symlink(), "existing private parent required")
        out = out.resolve()
        argv = [sys.executable, "-I", str(ROOT / IMPLEMENTATIONS[implementation]), url, "--source-id", source_id,
                "--allow-host", domain, "--authorize-network", "--confirm-public-scope",
                "--enable-wechat-article", "--out", str(out)]
        if implementation == "upstream-tool-candidate":
            argv[3:3] = ["--upstream-script", str(upstream_script), "--confirm-implementation-review"]
        # Fixed executable and arguments; no arbitrary shell or model-generated command.
        result["invocation_attempted"] = True
        child = (runner or subprocess.run)(argv, cwd=ROOT, shell=False, timeout=DEADLINE,
                                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                                           check=False)
        if child.returncode not in (0,2) or not out.is_dir() or out.is_symlink():
            return stop("no valid capture output; no retry", "execution-failed")
        rec = bridge.json_load(bridge.read_local(out,"source-record.json",bridge.MAX_RECORD))
        bridge.validate_record(rec)
        bridge.need(rec["source_id"] == source_id and rec["locator"] == url and rec["adapter"] == "wechat",
                    "capture does not match invocation")
        if rec["status"] == "blocked":
            bridge.need(child.returncode == 2 and not (out/"source-text.txt").exists()
                        and not (out/"source-text.txt").is_symlink(), "invalid blocked output")
            result.update(capture_validated=True, reason="adapter blocked; no retry; request authorized supplied text")
            return result
        bridge.need(child.returncode == 0, "inconsistent adapter exit")
        data = bridge.read_local(out,"source-text.txt",bridge.intake.MAX_BYTES)
        bridge.need(bridge.intake.sha(data) == rec["text_sha256"] and bool(data.decode("utf-8").strip()),
                    "missing or altered extracted text")
        # Learning plan only. No automatic derivation, skill invocation or model call.
        plan = bridge.preview.make_plan(app="knowledge-assistant",allow_draft=True,
            intent="learn",task_id=source_id,source_status="partial",category="knowledge",
            read_scope="confirmed",derive_scope="unknown")
        result.update(status="partial",capture_validated=True,reason=None,plan=plan,
                      coverage=rec["coverage"],record_sha256=bridge.canonical_digest(rec),
                      text_sha256=rec["text_sha256"])
        return result
    except subprocess.TimeoutExpired:
        return stop("deadline exceeded; do not consume incomplete output or retry", "execution-failed")
    except (ValueError,TypeError,KeyError,OSError,UnicodeError) as exc:
        return stop("rejected or invalid output: "+type(exc).__name__,
                    "execution-failed" if result["invocation_attempted"] else "blocked")

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("url")
    p.add_argument("--source-id",required=True)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--host",required=True)
    p.add_argument("--allow-draft",action="store_true")
    p.add_argument("--authorize-network",action="store_true")
    p.add_argument("--confirm-public-scope",action="store_true")
    p.add_argument("--confirm-egress-review",action="store_true")
    p.add_argument("--confirm-knowledge-non-sensitive",action="store_true")
    p.add_argument("--confirm-native-capabilities",action="store_true")
    p.add_argument("--implementation",choices=tuple(IMPLEMENTATIONS),default="zhul-adapt")
    p.add_argument("--upstream-script",type=Path)
    p.add_argument("--confirm-implementation-review",action="store_true")
    args = p.parse_args()
    result = invoke(**vars(args))
    print(json.dumps(result,ensure_ascii=False,allow_nan=False))
    return 0 if result["status"]=="partial" else 2

if __name__ == "__main__":
    raise SystemExit(main())
