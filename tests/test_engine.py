import tempfile
import unittest
from pathlib import Path

from aatn.engine import ContainmentEngine
from aatn.models import Action, SecurityEvent
from aatn.policy import Policy, PolicyConfig
from aatn.audit import AuditLog


class EngineTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.audit = AuditLog(str(Path(self.temp_dir.name) / "audit.sqlite3"))
        self.engine = ContainmentEngine(Policy(PolicyConfig(isolation_threshold=2)), self.audit)

    def tearDown(self):
        self.audit.close()
        self.temp_dir.cleanup()

    def event(self, kind, capability="read:public"):
        return SecurityEvent("session-1", "agent-1", kind, "demo-resource", capability, ("read:public",))

    def test_decoy_interaction_is_recorded_without_real_execution(self):
        decision = self.engine.handle(self.event("decoy_interaction"))
        self.assertEqual(decision.action, Action.DECOY)
        self.assertEqual(self.audit.count(), 1)

    def test_repeated_unauthorized_access_is_contained(self):
        self.engine.handle(self.event("operation", "read:secrets"))
        decision = self.engine.handle(self.event("operation", "read:secrets"))
        self.assertEqual(decision.action, Action.ISOLATE)
        self.assertTrue(self.engine.is_isolated("session-1"))

    def test_revoked_session_cannot_return_to_allow_state(self):
        self.engine.handle(self.event("policy_tampering"))
        decision = self.engine.handle(self.event("operation"))
        self.assertEqual(decision.action, Action.REVOKE_AND_ISOLATE)


if __name__ == "__main__":
    unittest.main()
