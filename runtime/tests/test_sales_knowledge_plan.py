import unittest
from runtime.sales_knowledge_plan import STAGES, plan


def ref(kind, **kw):
    item = {"kind": kind, "enterprise": "tenant-a", "status": "approved",
            "resource_id": "synthetic-" + kind, "revision": "1", "sha256": "a" * 64}
    item.update(kw)
    return item


class SalesKnowledgePlanTests(unittest.TestCase):
    def test_stage_coverage(self):
        self.assertEqual(len(STAGES), 35)
        for stage in STAGES:
            result = plan(intent="workflow", enterprise="tenant-a", stage=stage,
                          resources=[ref("sop", stage=stage)])
            self.assertIn("sop", result["selected"])

    def test_direct(self):
        self.assertEqual(plan(intent="direct", resources=[ref("policy")])["selected"], {})

    def test_contact_stop(self):
        self.assertEqual(plan(intent="closing", contact="stop")["status"], "stop")

    def test_tenant_isolation(self):
        result = plan(intent="closing", enterprise="tenant-b", stage="S7",
                      resources=[ref("sop", stage="S7")])
        self.assertNotIn("sop", result["selected"])

    def test_wrong_stage_and_unapproved(self):
        result = plan(intent="follow-up", enterprise="tenant-a", stage="S4",
                      resources=[ref("sop", stage="S7"), ref("policy", status="draft"),
                                 ref("guide", intent="objection")])
        self.assertEqual(result["selected"], {})

    def test_relevant_refs(self):
        result = plan(intent="follow-up", enterprise="tenant-a", stage="S4",
                      resources=[ref("sop", stage="S4"), ref("guide", intent="follow-up"),
                                 ref("knowledge", enterprise=None, intent="follow-up"),
                                 ref("profile"), ref("policy")])
        self.assertEqual(result["status"], "planned")
        self.assertEqual(result["specialist"], "sales-follow-up")
        self.assertEqual(len(result["selected"]), 5)

    def test_conflicting_versions(self):
        result = plan(intent="closing", enterprise="tenant-a", stage="S7",
                      resources=[ref("sop", stage="S7"), ref("sop", stage="S7", revision="2")])
        self.assertEqual(result["conflicts"], ["sop"])
        self.assertNotIn("sop", result["selected"])

    def test_missing_stage(self):
        result = plan(intent="workflow", enterprise="tenant-a",
                      resources=[ref("sop", stage="S7")])
        self.assertIn("sop", result["missing"])

    def test_bad_digest_and_revoked(self):
        result = plan(intent="closing", enterprise="tenant-a", stage="S7",
                      resources=[ref("sop", stage="S7", sha256="bad"),
                                 ref("policy", status="revoked")])
        self.assertEqual(result["selected"], {})

    def test_invalid_stage(self):
        self.assertEqual(plan(intent="workflow", stage="D8")["status"], "needs-input")

    def test_generic_no_company(self):
        result = plan(intent="follow-up", resources=[ref("profile"),
                      ref("knowledge", enterprise=None, intent="follow-up")])
        self.assertEqual(set(result["selected"]), {"knowledge"})


if __name__ == "__main__":
    unittest.main()
