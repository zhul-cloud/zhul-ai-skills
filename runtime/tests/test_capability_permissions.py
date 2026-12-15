import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from capability_permissions import decide, SALES_PRACTICE


class PermissionPolicyTest(unittest.TestCase):
    def policy(self, **updates):
        args = dict(lifecycle="draft", mode="practice", operation="public_search",
                    app_allowed=SALES_PRACTICE, selected=True, draft_consent=False,
                    task_scope=True, explicit_grant=False, host_confirmed=True,
                    public_input=True, relevant=True)
        args.update(updates)
        return decide(**args)

    def test_scoped_public_read_without_extra_consent(self):
        self.assertEqual(self.policy(), "allow")
        self.assertEqual(self.policy(operation="public_read"), "allow")

    def test_no_implicit_grant_for_nonpublic_operations(self):
        for operation in ("private_read", "workspace_write", "tool_execute", "send", "publish", "transact"):
            self.assertEqual(self.policy(operation=operation, app_allowed={operation}), "grant-required")

    def test_missing_or_negative_gates(self):
        for change, expected in [
            ({"selected":False}, "activation-required"),
            ({"host_confirmed":False}, "host-not-confirmed"),
            ({"host_confirmed":None}, "host-not-confirmed"),
            ({"task_scope":False}, "scope-required"),
            ({"relevant":False}, "scope-required"),
            ({"public_input":False}, "egress-denied"),
            ({"revoked":True}, "revoked"),
            ({"mode":"sandbox"}, "sandbox-denied"),
            ({"mode":"production"}, "production-blocked"),
        ]:
            with self.subTest(change=change):
                self.assertEqual(self.policy(**change), expected)

    def test_status_does_not_override_application_or_host(self):
        for lifecycle in ("draft", "verified", "released"):
            for op in ("send", "private_read", "workspace_write", "tool_execute", "transact"):
                self.assertEqual(self.policy(lifecycle=lifecycle, operation=op), "application-denied")
            self.assertEqual(self.policy(lifecycle=lifecycle, host_confirmed=False), "host-not-confirmed")
        self.assertEqual(self.policy(lifecycle="verified", explicit_grant=False), "allow")
        self.assertEqual(self.policy(lifecycle="released", mode="production"), "production-blocked")
        self.assertEqual(self.policy(lifecycle="released", mode="production", production_approved=True), "mode-denied")

    def test_l0_sandbox_and_generic_explicit_action(self):
        self.assertEqual(self.policy(operation="analyze", mode="sandbox", host_confirmed=False), "allow")
        self.assertEqual(self.policy(lifecycle="verified", operation="send", app_allowed={"send"},
                                     explicit_grant=False), "grant-required")
