from dataclasses import dataclass
from enum import Enum


class Action(str, Enum):
    ALLOW = "allow"
    DECOY = "decoy"
    RESTRICT = "restrict"
    ISOLATE = "isolate"
    REVOKE_AND_ISOLATE = "revoke_and_isolate"


@dataclass(frozen=True)
class SecurityEvent:
    session_id: str
    actor_id: str
    kind: str
    resource: str
    capability: str
    granted_capabilities: tuple[str, ...] = ()


@dataclass(frozen=True)
class Decision:
    action: Action
    reason: str
    route: str = "protected"
