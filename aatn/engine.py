from .audit import AuditLog
from .models import Action, Decision, SecurityEvent
from .policy import Policy


class ContainmentEngine:
    def __init__(self, policy: Policy | None = None, audit_log: AuditLog | None = None):
        self.policy = policy or Policy()
        self.audit_log = audit_log or AuditLog()
        self._isolated_sessions: set[str] = set()
        self._revoked_sessions: set[str] = set()

    def handle(self, event: SecurityEvent) -> Decision:
        if event.session_id in self._revoked_sessions:
            decision = Decision(Action.REVOKE_AND_ISOLATE, "Session credentials were revoked.")
        elif event.session_id in self._isolated_sessions:
            decision = Decision(Action.ISOLATE, "Session remains isolated.")
        else:
            decision = self.policy.evaluate(event)

        if decision.action in {Action.ISOLATE, Action.REVOKE_AND_ISOLATE}:
            self._isolated_sessions.add(event.session_id)
        if decision.action == Action.REVOKE_AND_ISOLATE:
            self._revoked_sessions.add(event.session_id)

        self.audit_log.record(event, decision)
        return decision

    def is_isolated(self, session_id: str) -> bool:
        return session_id in self._isolated_sessions

    def is_revoked(self, session_id: str) -> bool:
        return session_id in self._revoked_sessions
