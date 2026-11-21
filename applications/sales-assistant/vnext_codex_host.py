#!/usr/bin/env python3
"""Explicitly opt-in local Codex bridge for ZHUL vNext synthetic Draft.

No model invocation is performed by default. Live invocation requires --run,
an exact acknowledgement and an output directory outside the repository.
This is NOT an ERP adapter or real customer-data permission system.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[2]
CANDIDATE_PATH = Path(__file__).with_name("vnext_draft_candidate.py")
CANDIDATE_MODULE = importlib.util.spec_from_file_location("zhul_vnext_draft_candidate", CANDIDATE_PATH)
candidate = importlib.util.module_from_spec(CANDIDATE_MODULE)
sys.modules[CANDIDATE_MODULE.name] = candidate
CANDIDATE_MODULE.loader.exec_module(candidate)

MODEL = "gpt-6.1-sol"
ACK = "I_AUTHORIZE_ONE_LOCAL_DRAFT_MODEL_CALL"
MAX_PROMPT_BYTES = 160_000
MAX_RESPONSE_BYTES = 65_536

OUTPUT_SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "properties": {
        "status": {"type": "string", "enum": ["answer", "needs-input", "hold", "blocked"]},
        "assistant_text": {"type": ["string", "null"]},
        "draft": {"type": ["string", "null"]},
        "next_action": {"type": ["string", "null"]},
    },
    "required": ["status", "assistant_text", "draft", "next_action"],
}

TOOL_TYPES = frozenset({
    "command_execution", "file_change", "mcp_tool_call", "web_search",
    "browser", "image_generation", "tool_call",
})


def codex_args(reply_path: Path, schema_path: Path, *, model: str = MODEL) -> list[str]:
    """Fixed allowlisted flags; no shell, no auto model substitution."""
    if model != MODEL:
        raise ValueError("model-not-allowlisted")
    return [
        "codex", "exec", "--ignore-user-config", "--skip-git-repo-check",
        "--model", model, "--sandbox", "read-only", "--ephemeral",
        "--json", "--output-schema", str(schema_path),
        "--output-last-message", str(reply_path), "-",
    ]


def audit_events(raw: str) -> dict:
    """Machine-observable event checks; this is NOT sandbox enforcement."""
    types, threads, tools_used, completed = [], [], set(), False
    try:
        for line in raw.splitlines():
            if not line.strip():
                continue
            event = json.loads(line)
            kind = event["type"]
            types.append(kind)
            if kind == "thread.started" and isinstance(event.get("thread_id"), str):
                threads.append(event["thread_id"])
            if kind == "turn.completed":
                completed = True
            item = event.get("item", {})
            if isinstance(item, dict) and item.get("type") in TOOL_TYPES:
                tools_used.add(item["type"])
            if kind.startswith("item.") and not isinstance(item, dict):
                raise ValueError("unexpected-item-shape")
    except (ValueError, KeyError, TypeError, AttributeError):
        return {"status": "invalid-host-jsonl", "thread_ids": [],
                "completed": False, "tools_seen": []}
    if tools_used:
        status = "unexpected-tool-use"
    elif not completed or len(threads) != 1 or "turn.failed" in types or "error" in types:
        status = "incomplete-host-turn"
    else:
        status = "host-turn-reported"
    return {"status": status, "thread_ids": threads,
            "completed": completed, "tools_seen": sorted(tools_used)}


def _safe_target(out: Path):
    """Avoid repository writes and existing output destinations."""
    out = out.expanduser().resolve()
    if ROOT == out or ROOT in out.parents:
        raise ValueError("output-must-be-outside-repository")
    if out.exists():
        raise ValueError("output-directory-already-exists")
    if not out.parent.is_dir():
        raise ValueError("output-parent-not-found")
    return out


def run_synthetic(spec: dict, *, approval=None, out_dir: Path,
                  acknowledged=False, model: str = MODEL,
                  runner=subprocess.run, timeout=180) -> dict:
    """One explicit single-turn call, no automatic retries and no sending."""
    bundle = candidate.build(spec, approval=approval)
    if bundle["status"] != "manual-model-input-ready":
        return {"status": bundle["status"], "model_called": False}
    if not acknowledged:
        return {"status": "model-call-not-authorized", "model_called": False}
    if model != MODEL or len(bundle["prompt"].encode("utf-8")) > MAX_PROMPT_BYTES:
        return {"status": "unsupported-model-or-prompt", "model_called": False}
    out_dir = _safe_target(out_dir)
    out_dir.mkdir(mode=0o700)
    # Persist the exact request before invocation, including failed/timeout turns.
    (out_dir / "input.json").write_text(json.dumps(spec, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    (out_dir / "prompt.txt").write_bytes(bundle["prompt"].encode("utf-8"))
    (out_dir / "request.json").write_text(json.dumps(
        bundle["_packet"]["request"], ensure_ascii=False, sort_keys=True,
        separators=(",", ":")), encoding="utf-8")
    receipt = {
        "status": "host-not-run", "model_called": False,
        "host_invocation_attempted": False,
        "requested_model": model, "observed_model": "unknown",
        "request_sha256": bundle["request_sha256"],
        "prompt_sha256": bundle["prompt_sha256"],
        "candidate_sha256": bundle["candidate_sha256"],
        "loaded_references": bundle["loaded_references"],
        "loaded_files": [
            {"path": path, "sha256": candidate.digest((ROOT / path).read_bytes())}
            for path in dict.fromkeys([candidate.MANIFEST, *candidate.BASELINE,
                                      candidate.CANDIDATE,
                                      *(r["path"] for r in bundle["loaded_references"])])
        ],
        "evidence": bundle["evidence"],
        "cost": "unknown", "billing_verified": False,
        "sent_to_customer": False, "semantic_quality": "not-assessed",
    }
    with TemporaryDirectory(prefix="zhul-vnext-host-") as tmp:
        isolated = Path(tmp)
        response_path = isolated / "final-response.json"
        schema_path = isolated / "schema.json"
        schema_path.write_text(json.dumps(OUTPUT_SCHEMA, sort_keys=True), encoding="utf-8")
        args = codex_args(response_path, schema_path, model=model)
        # Read-only host model sandbox, ephemeral session and empty working dir.
        # API-key env variables are removed to avoid automatic pay-as-you-go fallback.
        env = os.environ.copy()
        for key in ("OPENAI_API_KEY", "CODEX_API_KEY", "CODEX_ACCESS_TOKEN"):
            env.pop(key, None)
        receipt["host_invocation_attempted"] = True
        try:
            completed = runner(args, input=bundle["prompt"], text=True,
                               stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                               cwd=isolated, env=env, timeout=timeout, check=False)
            (out_dir / "host-events.jsonl").write_text(completed.stdout, encoding="utf-8")
            (out_dir / "host-stderr.txt").write_text(completed.stderr, encoding="utf-8")
            receipt["host_exit_code"] = completed.returncode
            receipt["host_events_sha256"] = candidate.digest(completed.stdout.encode("utf-8"))
            audit = audit_events(completed.stdout)
            receipt["host_audit"] = audit
            receipt["model_called"] = completed.returncode == 0 and audit["status"] == "host-turn-reported"
            if completed.returncode != 0:
                receipt["status"] = "host-error"
            elif audit["status"] != "host-turn-reported":
                receipt["status"] = audit["status"]
            elif not response_path.is_file() or response_path.stat().st_size > MAX_RESPONSE_BYTES:
                receipt["status"] = "missing-or-oversized-response"
            else:
                raw = response_path.read_bytes()
                # Preserve raw unedited first message, do not autofix malformed JSON.
                (out_dir / "model-first-response.json").write_bytes(raw)
                shape = candidate.verify_reply(bundle, raw)
                receipt["response_check"] = shape
                receipt["status"] = "human-review-required" if shape["status"] == "human-review-required" else "invalid-model-response"
                receipt["actual_response_sha256"] = candidate.digest(raw)
        except subprocess.TimeoutExpired as exc:
            receipt["status"] = "host-timeout"
            for filename, partial in (("host-events.jsonl", exc.stdout),
                                      ("host-stderr.txt", exc.stderr)):
                raw = partial if isinstance(partial, bytes) else (partial or "").encode("utf-8")
                (out_dir / filename).write_bytes(raw)
            events = (out_dir / "host-events.jsonl").read_bytes()
            receipt["host_events_sha256"] = candidate.digest(events)
            receipt["host_audit"] = audit_events(events.decode("utf-8", errors="replace"))
        except (OSError, ValueError, TypeError) as exc:
            receipt["status"] = "host-execution-error"
            receipt["error_type"] = type(exc).__name__
        # Preserve any first response even when host audit or execution fails.
        if response_path.is_file():
            raw = response_path.read_bytes()
            (out_dir / "model-first-response.json").write_bytes(raw)
            receipt["actual_response_sha256"] = candidate.digest(raw)
    receipt["recorded_at_utc"] = datetime.now(timezone.utc).isoformat()
    (out_dir / "human-review.json").write_text(json.dumps({
        "status": "pending", "reviewer_type": "human", "reviewer": None,
        "prompt_sha256": receipt["prompt_sha256"],
        "response_sha256": receipt.get("actual_response_sha256"),
        "decision": None, "notes": None,
    }, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    (out_dir / "receipt.json").write_text(json.dumps(receipt, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    return receipt


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="vNext synthetic Codex host; default is no model call")
    p.add_argument("--input", type=Path, required=True)
    p.add_argument("--out-dir", type=Path)
    p.add_argument("--run", action="store_true", help="one real model call, subject to existing quota")
    p.add_argument("--acknowledge", default="", help=f"must equal {ACK} when --run")
    p.add_argument("--model", default=MODEL)
    args = p.parse_args(argv)
    spec = json.loads(args.input.read_text(encoding="utf-8"))
    bundle = candidate.build(spec)
    if not args.run:
        summary = {"status": bundle["status"], "model_called": False,
                   "would_call_model": MODEL,
                   "prompt_sha256": bundle.get("prompt_sha256"),
                   "loaded_references": bundle.get("loaded_references", [])}
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return 0 if bundle["status"] == "manual-model-input-ready" else 2
    if args.acknowledge != ACK or not args.out_dir:
        p.error("--run needs --out-dir and exact --acknowledge; local quota/cost must be independently confirmed")
    result = run_synthetic(spec, out_dir=args.out_dir, acknowledged=True, model=args.model)
    print(json.dumps({k: v for k, v in result.items()
                      if k not in ("loaded_references",)}, ensure_ascii=False, indent=2))
    return 0 if result["status"] == "human-review-required" else 2


if __name__ == "__main__":
    raise SystemExit(main())
