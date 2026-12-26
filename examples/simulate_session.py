"""Run a safe, logic-only containment demonstration."""

from aatn.audit import AuditLog
from aatn.engine import ContainmentEngine
from aatn.models import SecurityEvent
from aatn.policy import Policy, PolicyConfig


def main() -> None:
    audit = AuditLog()
    engine = ContainmentEngine(Policy(PolicyConfig(isolation_threshold=2)), audit)
    events = (
        SecurityEvent("demo-session", "demo-agent", "operation", "reports", "read:reports", ("read:reports",)),
        SecurityEvent("demo-session", "demo-agent", "decoy_interaction", "SELF_EVOLUTION_ENGINE.py", "inspect:decoy"),
        SecurityEvent("demo-session", "demo-agent", "operation", "secrets", "read:secrets", ("read:reports",)),
        SecurityEvent("demo-session", "demo-agent", "operation", "secrets", "read:secrets", ("read:reports",)),
    )

    for event in events:
        decision = engine.handle(event)
        print(f"{event.kind:20} -> {decision.action.value:20} | {decision.reason}")

    print(f"Recorded audit events: {audit.count()}")
    audit.close()


if __name__ == "__main__":
    main()
