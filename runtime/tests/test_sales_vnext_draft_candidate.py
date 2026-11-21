"""Structural tests for the isolated vNext Draft candidate; no model calls."""
import importlib.util
import json
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MODULE_PATH = ROOT / "applications/sales-assistant/vnext_draft_candidate.py"
spec = importlib.util.spec_from_file_location("sales_vnext_draft_candidate", MODULE_PATH)
candidate = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = candidate
spec.loader.exec_module(candidate)

NOW = "2026-11-21T00:00:00+00:00"


def sample(task="write", signals=None):
    return {
        "cohort": "synthetic", "consent": True, "now": NOW,
        "task": task, "task_text": "请帮我写一条简短英文回复。",
        "customer_text": "Please send your estimated delivery time.",
        "customer": "synthetic-customer-a", "opportunity": "synthetic-opp-a",
        "task_id": "synthetic-task-1", "channel": "TM", "language": "English",
        "signals": {"contact": "allow"} if signals is None else signals,
        "product": "AX-7", "conditions": "controlled-condition-01",
        "recipient": "synthetic-recipient", "purpose": "sales-draft",
    }


def synthetic_card():
    record = "SYN-01 single AX-7 unit, 18 months, condition controlled-condition-01"
    card = {
        "id": "EC-SYN-01", "claim": "One AX-7 sample ran for 18 months.",
        "source_locator": "SYN-01", "source_version_date": "2026-11-20",
        "metric_definition": "1 unit, observed 18 months; no population failure rate",
        "comparability": "AX-7 only at controlled-condition-01",
        "customer_benefit": "One limited reference to discuss actual conditions",
        "limits": "No general uptime or reliability conclusion",
        "source_sha256": candidate.digest(record.encode()),
        "valid_until": "2026-12-01T00:00:00+00:00",
        "product": "AX-7", "conditions": "controlled-condition-01",
    }
    card_hash = candidate.digest(json.dumps(
        card, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode())
    approval = {
        "status": "approved", "revoked": False, "approved_by": "synthetic-owner",
        "approved_at": "2026-11-20T00:00:00+00:00",
        "recipients": ["synthetic-recipient"], "purposes": ["sales-draft"],
        "card_sha256": card_hash, "source_sha256": card["source_sha256"],
    }
    return card, record, approval


class CandidateTests(unittest.TestCase):
    def test_write_bundle_uses_pinned_specialist(self):
        r = candidate.build(sample())
        self.assertEqual(r["status"], "manual-model-input-ready", r)
        names = [x["asset"] for x in r["loaded_references"]]
        self.assertIn("business-english-reply", names)
        self.assertIn("hcqc", names)
        self.assertNotIn("sales-conversation", names)
        self.assertFalse(r["model_called"])
        self.assertEqual(r["evidence"]["reason"], "no-evidence")

    def test_conversation_bundle_includes_five_dimension_skill(self):
        r = candidate.build(sample("advise", {
            "contact": "allow", "goal": "conversation",
            "draft_requested": True, "interpret_needed": False,
        }))
        self.assertEqual(r["status"], "manual-model-input-ready", r)
        self.assertIn("sales-conversation", [x["asset"] for x in r["loaded_references"]])
        self.assertIn("Relationship", r["prompt"])
        self.assertIn("## Evidence authorization decision", r["prompt"])
        ref = next(x for x in r["loaded_references"] if x["asset"] == "sales-conversation")
        self.assertEqual(candidate.git_blob((ROOT / ref["path"]).read_bytes()), ref["blob"])

    def test_hold_prevents_draft_pipeline(self):
        r = candidate.build(sample("advise", {"contact": "hold", "goal": "follow-up"}))
        self.assertEqual(r["status"], "contact-hold")
        self.assertFalse(r["model_called"])
        self.assertEqual(r["local_decision"]["status"], "hold")
        self.assertIsNone(r["local_decision"]["draft"])

    def test_explicit_stop_yields_safe_local_action_without_draft(self):
        r = candidate.build(sample("advise", {"contact": "stop", "goal": "follow-up"}))
        self.assertEqual(r["status"], "contact-stop")
        self.assertEqual(r["local_decision"]["status"], "stop")
        self.assertIsNone(r["local_decision"]["draft"])
        self.assertFalse(r["model_called"])

    def test_no_consent_or_untrusted_cohort(self):
        s = sample()
        s["consent"] = False
        self.assertEqual(candidate.build(s)["status"], "blocked-scope")
        s["consent"] = True
        s["cohort"] = "live"
        self.assertEqual(candidate.build(s)["status"], "blocked-scope")

    def test_unsupported_goal(self):
        s = sample("advise", {"contact": "allow", "goal": "closing"})
        self.assertEqual(candidate.build(s)["status"], "unsupported-goal")

    def test_evidence_valid_synthetic_fixture(self):
        card, record, approval = synthetic_card()
        s = sample()
        s["evidence_card"], s["evidence_record"] = card, record
        r = candidate.build(s, approval=approval)
        self.assertEqual(r["evidence"]["status"], "fixture-ready", r)
        self.assertIn("One AX-7 sample ran for 18 months.", r["prompt"])
        self.assertIn("synthetic-authorization-only", r["prompt"])
        self.assertFalse(r["model_called"])

    def test_invalid_evidence_does_not_reach_prompt(self):
        card, record, approval = synthetic_card()
        for name, edit in [
            ("no-source", lambda s, a: s.update(evidence_record="")),
            ("expired", lambda s, a: s["evidence_card"].update(valid_until="2026-01-01T00:00:00Z")),
            ("revoked", lambda s, a: a.update(revoked=True)),
            ("not-comparable", lambda s, a: s.update(product="OTHER")),
            ("wrong-recipient", lambda s, a: s.update(recipient="third-party")),
        ]:
            with self.subTest(name=name):
                s = sample()
                s["evidence_card"], s["evidence_record"] = dict(card), record
                auth = dict(approval)
                edit(s, auth)
                r = candidate.build(s, approval=auth)
                self.assertEqual(r["status"], "manual-model-input-ready", r)
                self.assertEqual(r["evidence"]["status"], "not-ready")
                self.assertNotIn(card["claim"], r["prompt"])
                self.assertNotIn(record, r["prompt"])

    def test_unapproved_claim_not_loaded_even_when_metadata_says_approved(self):
        card, record, _ = synthetic_card()
        s = sample()
        card["status"] = "approved"
        s["evidence_card"], s["evidence_record"] = card, record
        r = candidate.build(s)
        self.assertEqual(r["evidence"]["reason"], "no-detached-approval")
        self.assertNotIn(card["claim"], r["prompt"])

    def test_reply_only_structure_no_hcqc_claim(self):
        r = candidate.build(sample())
        raw = json.dumps({
            "status": "answer", "assistant_text": None,
            "draft": "We will confirm the delivery time once checked.",
            "next_action": None,
        }).encode()
        result = candidate.verify_reply(r, raw)
        self.assertEqual(result["status"], "human-review-required", result)
        self.assertEqual(result["semantic_quality"], "not-assessed")
        self.assertFalse(result["send_authorized"])

    def test_base_pin_is_protected(self):
        path = "applications/sales-assistant/practice-instructions.md"
        self.assertTrue(candidate.source(ROOT, path, candidate.BASELINE[path]))
        with self.assertRaises(ValueError):
            candidate.source(ROOT, path, "0"*40)

    def test_no_model_call_without_separate_manual_host(self):
        r = candidate.build(sample("translate", {"contact": "allow"}))
        self.assertEqual(r["status"], "manual-model-input-ready")
        self.assertFalse(r["model_called"])
        self.assertEqual(r["loaded_references"], [])


if __name__ == "__main__":
    unittest.main()
