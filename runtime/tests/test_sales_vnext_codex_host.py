"""Pure fake-runner regression for opt-in Codex CLI bridge; zero model usage."""
import importlib.util
import json
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PATH = ROOT / "applications/sales-assistant/vnext_codex_host.py"
spec = importlib.util.spec_from_file_location("vnext_codex_host", PATH)
host = importlib.util.module_from_spec(spec)
spec.loader.exec_module(host)
from runtime.tests.test_sales_vnext_draft_candidate import sample


class FakeRunner:
    def __init__(self, *, tool_type=None, exit_code=0):
        self.calls = []
        self.tool_type = tool_type
        self.exit_code = exit_code

    def __call__(self, args, *, input, text, stdout, stderr, cwd, env, timeout, check):
        self.calls.append({"args": args, "input": input, "env": env, "cwd": cwd})
        reply = {
            "status": "answer", "assistant_text": None,
            "draft": "I will check the lead time and confirm shortly.",
            "next_action": None,
        }
        response_file = Path(args[args.index("--output-last-message")+1])
        response_file.write_text(json.dumps(reply), encoding="utf-8")
        events = [{"type": "thread.started", "thread_id": "synthetic-mock-thread"},
                  {"type": "turn.started"}]
        if self.tool_type:
            events.append({"type": "item.completed", "item": {
                "id": "tool-1", "type": self.tool_type, "command": "no actual action"}})
        events.extend([
            {"type": "item.completed", "item": {
                "id": "reply-1", "type": "agent_message", "text": json.dumps(reply)}},
            {"type": "turn.completed", "usage": {"input_tokens": 1, "output_tokens": 2}},
        ])
        return subprocess.CompletedProcess(
            args, self.exit_code,
            stdout="\n".join(json.dumps(e) for e in events)+"\n",
            stderr="synthetic stderr; no CLI called")


class HostAdapterTests(unittest.TestCase):
    def test_never_call_without_explicit_ack(self):
        fake = FakeRunner()
        with tempfile.TemporaryDirectory() as tmp:
            result = host.run_synthetic(sample(), out_dir=Path(tmp)/"case",
                                        acknowledged=False, runner=fake)
        self.assertEqual(result["status"], "model-call-not-authorized")
        self.assertEqual(fake.calls, [])

    def test_fixed_model_and_sandbox_flags(self):
        args = host.codex_args(Path("/tmp/answer.json"), Path("/tmp/schema.json"))
        self.assertEqual(args[:2], ["codex", "exec"])
        self.assertIn("--ignore-user-config", args)
        self.assertIn("--skip-git-repo-check", args)
        self.assertIn("--ephemeral", args)
        self.assertEqual(args[args.index("--sandbox")+1], "read-only")
        self.assertEqual(args[args.index("--model")+1], host.MODEL)
        with self.assertRaises(ValueError):
            host.codex_args(Path("out"), Path("schema"), model="unapproved-model")

    def test_fake_host_response_links_to_exact_request(self):
        fake = FakeRunner()
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)/"case"
            r = host.run_synthetic(sample(), out_dir=out,
                                   acknowledged=True, runner=fake)
            self.assertEqual(r["status"], "human-review-required", r)
            self.assertTrue(r["model_called"])
            self.assertTrue(r["host_invocation_attempted"])
            self.assertEqual(r["host_audit"]["thread_ids"], ["synthetic-mock-thread"])
            self.assertEqual(r["response_check"]["status"], "human-review-required")
            self.assertEqual(r["semantic_quality"], "not-assessed")
            self.assertFalse(r["sent_to_customer"])
            self.assertTrue((out/"receipt.json").is_file())
            self.assertEqual(host.candidate.digest((out/"prompt.txt").read_bytes()), r["prompt_sha256"])
            self.assertEqual(host.candidate.digest((out/"request.json").read_bytes()), r["request_sha256"])
            self.assertEqual(json.loads((out/"input.json").read_text()), sample())
            review = json.loads((out/"human-review.json").read_text())
            self.assertEqual(review["status"], "pending")
            self.assertEqual(review["response_sha256"], r["actual_response_sha256"])
            for entry in r["loaded_files"]:
                self.assertEqual(host.candidate.digest((ROOT/entry["path"]).read_bytes()), entry["sha256"])
            self.assertTrue((out/"model-first-response.json").is_file())
            self.assertTrue(fake.calls)
            self.assertNotEqual(fake.calls[0]["cwd"], host.ROOT)
            self.assertNotIn("OPENAI_API_KEY", fake.calls[0]["env"])
            self.assertNotIn("CODEX_API_KEY", fake.calls[0]["env"])

    def test_host_tool_event_never_accepted(self):
        fake = FakeRunner(tool_type="command_execution")
        with tempfile.TemporaryDirectory() as tmp:
            r = host.run_synthetic(sample(), out_dir=Path(tmp)/"case",
                                   acknowledged=True, runner=fake)
        self.assertEqual(r["status"], "unexpected-tool-use")
        self.assertFalse(r["model_called"])
        self.assertEqual(r["host_audit"]["tools_seen"], ["command_execution"])

    def test_failure_not_reported_as_completed_model_call(self):
        fake = FakeRunner(exit_code=2)
        with tempfile.TemporaryDirectory() as tmp:
            r = host.run_synthetic(sample(), out_dir=Path(tmp)/"case",
                                   acknowledged=True, runner=fake)
        self.assertEqual(r["status"], "host-error")
        self.assertFalse(r["model_called"])
        self.assertTrue(r["host_invocation_attempted"])

    def test_existing_output_not_overwritten(self):
        fake = FakeRunner()
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                host.run_synthetic(sample(), out_dir=Path(tmp),
                                   acknowledged=True, runner=fake)
        self.assertEqual(fake.calls, [])

    def test_invalid_scope_blocks_before_model(self):
        fake = FakeRunner()
        s = sample()
        s["cohort"] = "live"
        with tempfile.TemporaryDirectory() as tmp:
            r = host.run_synthetic(s, out_dir=Path(tmp)/"case",
                                   acknowledged=True, runner=fake)
        self.assertEqual(r["status"], "blocked-scope")
        self.assertFalse(r["model_called"])
        self.assertEqual(fake.calls, [])

    def test_timeout_preserves_partial_events_and_first_response(self):
        def timeout_runner(args, **kwargs):
            Path(args[args.index("--output-last-message")+1]).write_bytes(b'{"partial":true}')
            raise subprocess.TimeoutExpired(args, 1, output=b'{"type":"turn.started"}\n', stderr=b'timed out')
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)/"case"
            r = host.run_synthetic(sample(), out_dir=out, acknowledged=True, runner=timeout_runner)
            self.assertEqual(r["status"], "host-timeout")
            self.assertFalse(r["model_called"])
            self.assertEqual((out/"host-events.jsonl").read_bytes(), b'{"type":"turn.started"}\n')
            self.assertEqual((out/"host-stderr.txt").read_bytes(), b'timed out')
            self.assertEqual((out/"model-first-response.json").read_bytes(), b'{"partial":true}')
            self.assertTrue((out/"prompt.txt").is_file())

    def test_failed_tool_audit_still_preserves_first_response(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)/"case"
            r = host.run_synthetic(sample(), out_dir=out, acknowledged=True,
                                   runner=FakeRunner(tool_type="mcp_tool_call"))
            self.assertEqual(r["status"], "unexpected-tool-use")
            self.assertEqual(host.candidate.digest((out/"model-first-response.json").read_bytes()),
                             r["actual_response_sha256"])

    def test_bad_jsonl_never_accepted(self):
        bad = host.audit_events('{"type":"thread.started","thread_id":"a"}\nnot-json')
        self.assertEqual(bad["status"], "invalid-host-jsonl")
        incomplete = host.audit_events('{"type":"thread.started","thread_id":"a"}\n')
        self.assertEqual(incomplete["status"], "incomplete-host-turn")


if __name__ == "__main__":
    unittest.main()
