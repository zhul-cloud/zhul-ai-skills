import unittest
from datetime import datetime, timezone
from hashlib import sha256
from runtime.sales_integration_preflight import preflight

NOW = datetime(2026, 11, 16, tzinfo=timezone.utc)
SCOPE = dict(cohort="synthetic", host_verified=True, task_authorized=True,
             enterprise="synthetic-a", customer="customer-a", opportunity="opp-a")
EXP = "2026-12-01T00:00:00+00:00"


def resource(kind="guide", **changes):
    content = "Synthetic reviewed excerpt for " + kind
    r = dict(kind=kind, resource_id="synthetic-" + kind, revision="1", content=content,
             sha256=sha256(content.encode()).hexdigest(), cohort="synthetic",
             enterprise=None if kind == "knowledge" else "synthetic-a", intent="follow-up",
             stage="S4", trigger="read-confirmed", host_verified=True, status="approved",
             rights="approved", expires_at=EXP)
    r.update(changes)
    return r


def fact(**changes):
    f = dict(cohort="synthetic", host_verified=True, enterprise="synthetic-a", customer="customer-a",
             opportunity="opp-a", kind="business_fact", key="quote", value="synthetic quote",
             evidence_ref="synthetic-evidence", status="verified", sensitivity="ordinary",
             relevant=True, expires_at=EXP)
    f.update(changes)
    return f


class IntegrationPreflightTests(unittest.TestCase):
    def run_case(self, **changes):
        values = dict(scope=SCOPE, intent="follow-up", contact="allow", stage="S4",
                      stage_catalog={"S4", "S7"}, trigger="read-confirmed", requested_kinds=["knowledge", "sop", "guide"],
                      resources=[resource("knowledge"), resource("sop"), resource()], context=[fact()], now=NOW)
        values.update(changes)
        return preflight(**values)

    def test_full_review_packet(self):
        r = self.run_case()
        self.assertEqual(r["status"], "review-only-ready")
        self.assertEqual(r["specialist"], "sales-follow-up")
        self.assertEqual({x["kind"] for x in r["resources"]}, {"knowledge", "sop", "guide"})
        self.assertEqual(len(r["context"]), 1)
        self.assertFalse(r["external_actions"] or r["model_called"])

    def test_direct_is_minimal(self):
        r = self.run_case(intent="direct")
        self.assertEqual(r["status"], "direct-no-extra-context")
        self.assertEqual(r["resources"] + r["context"], [])

    def test_requested_only(self):
        r = self.run_case(requested_kinds=["guide"])
        self.assertEqual([x["kind"] for x in r["resources"]], ["guide"])
        self.assertEqual(r["missing"], [])

    def test_read_unknown(self):
        r = self.run_case(trigger=None)
        self.assertEqual(r["missing"], ["guide"])
        self.assertNotIn("guide", [x["kind"] for x in r["resources"]])

    def test_draft_resources(self):
        r = self.run_case(resources=[resource(status="draft")])
        self.assertEqual(r["resources"], [])
        self.assertEqual(r["status"], "review-only-partial")

    def test_content_tampering(self):
        r = self.run_case(resources=[resource(content="different")])
        self.assertEqual(r["resources"], [])

    def test_approved_revoked_conflict(self):
        r = self.run_case(resources=[resource(), resource(status="revoked")])
        self.assertEqual(r["status"], "conflict")
        self.assertEqual(r["resources"] + r["context"], [])

    def test_switch(self):
        r = self.run_case(context=[fact(customer="customer-b"), fact(opportunity="opp-b"), fact(sensitivity="restricted")])
        self.assertEqual(r["context"], [])

    def test_stop(self):
        self.assertEqual(self.run_case(contact="stop")["status"], "contact-stop")

    def test_withdraw_permission(self):
        self.assertEqual(self.run_case(scope={**SCOPE, "task_authorized": False})["status"], "blocked")

    def test_live_blocked(self):
        self.assertEqual(self.run_case(scope={**SCOPE, "cohort": "live"})["status"], "blocked")

    def test_stage_unknown(self):
        self.assertEqual(self.run_case(stage="INVALID")["status"], "needs-input")

    def test_service_under_stop_internal_only(self):
        r = self.run_case(intent="service", contact="stop", resources=[resource(intent="service")])
        self.assertEqual(r["resources"], [])
        self.assertFalse(r["external_actions"] or r["model_called"])

    def test_malformed_metadata(self):
        r = self.run_case(resources=[resource(resource_id=[])])
        self.assertEqual(r["resources"], [])

    def test_context_conflict(self):
        r = self.run_case(context=[fact(), fact(value="contradictory")])
        self.assertEqual(r["status"], "conflict")
        self.assertEqual(r["context"] + r["resources"], [])


if __name__ == "__main__":
    unittest.main()
