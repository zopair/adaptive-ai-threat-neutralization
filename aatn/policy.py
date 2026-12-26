from dataclasses import dataclass

from .models import Action, Decision, SecurityEvent


@dataclass(frozen=True)
class PolicyConfig:
    isolation_threshold: int = 3

    def __post_init__(self):
        if self.isolation_threshold < 1:
            raise ValueError("isolation_threshold must be at least 1")


class Policy:
    CRITICAL_EVENTS = frozenset({"policy_tampering", "sandbox_escape", "credential_theft"})

    def __init__(self, config: PolicyConfig | None = None):
        self.config = config or PolicyConfig()
        self._unauthorized_attempts: dict[str, int] = {}

    def evaluate(self, event: SecurityEvent) -> Decision:
        if not event.session_id or not event.actor_id:
            return Decision(Action.RESTRICT, "Missing session or actor identity.")

        if event.kind in self.CRITICAL_EVENTS:
            return Decision(Action.REVOKE_AND_ISOLATE, f"Critical security event: {event.kind}.")

        if event.kind == "decoy_interaction":
            return Decision(Action.DECOY, "Interaction routed to inert deception resources.", "decoy")

        if event.kind == "resource_abuse":
            return Decision(Action.RESTRICT, "Resource budget exceeded; request throttled.")

        if event.kind != "operation":
            return Decision(Action.RESTRICT, "Unknown event type; default-deny policy applied.")

        if event.capability in event.granted_capabilities:
            return Decision(Action.ALLOW, "Capability is explicitly granted.")

        attempts = self._unauthorized_attempts.get(event.session_id, 0) + 1
        self._unauthorized_attempts[event.session_id] = attempts
        if attempts >= self.config.isolation_threshold:
            return Decision(Action.ISOLATE, "Repeated unauthorized capability requests.")
        return Decision(Action.RESTRICT, "Requested capability is not granted.")
