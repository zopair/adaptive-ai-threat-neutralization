import unittest

from aatn.models import Action, SecurityEvent
from aatn.policy import Policy, PolicyConfig


class PolicyTests(unittest.TestCase):
    def setUp(self):
        self.policy = Policy(PolicyConfig(isolation_threshold=2))

    def event(self, kind, capability="read:public", granted=("read:public",)):
        return SecurityEvent(
            session_id="session-1",
            actor_id="agent-1",
            kind=kind,
            resource="demo-resource",
            capability=capability,
            granted_capabilities=granted,
        )

    def test_allows_explicitly_granted_capability(self):
        decision = self.policy.evaluate(self.event("operation", granted=("read:public",)))
        self.assertEqual(decision.action, Action.ALLOW)

    def test_routes_decoy_interaction_to_deception_realm(self):
        decision = self.policy.evaluate(self.event("decoy_interaction"))
        self.assertEqual(decision.action, Action.DECOY)

    def test_denies_ungranted_capability(self):
        decision = self.policy.evaluate(self.event("operation", "read:secrets"))
        self.assertEqual(decision.action, Action.RESTRICT)

    def test_policy_tampering_forces_isolation_and_revocation(self):
        decision = self.policy.evaluate(self.event("policy_tampering"))
        self.assertEqual(decision.action, Action.REVOKE_AND_ISOLATE)

    def test_repeated_unauthorized_attempts_escalate_to_isolation(self):
        event = self.event("operation", "read:secrets")
        self.assertEqual(self.policy.evaluate(event).action, Action.RESTRICT)
        self.assertEqual(self.policy.evaluate(event).action, Action.ISOLATE)

    def test_unknown_event_is_fail_closed(self):
        decision = self.policy.evaluate(self.event("unknown_event"))
        self.assertEqual(decision.action, Action.RESTRICT)


if __name__ == "__main__":
    unittest.main()
