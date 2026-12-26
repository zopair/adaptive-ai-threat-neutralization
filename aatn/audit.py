import json
import sqlite3
from dataclasses import asdict
from pathlib import Path

from .models import Decision, SecurityEvent


class AuditLog:
    def __init__(self, db_path: str = ":memory:"):
        self.db_path = db_path
        if db_path != ":memory:":
            Path(db_path).parent.mkdir(parents=True, exist_ok=True)
        self._connection = sqlite3.connect(db_path)
        self._connection.execute(
            """CREATE TABLE IF NOT EXISTS security_events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT NOT NULL,
                actor_id TEXT NOT NULL,
                event_json TEXT NOT NULL,
                decision_json TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )"""
        )
        self._connection.commit()

    def record(self, event: SecurityEvent, decision: Decision) -> None:
        self._connection.execute(
            "INSERT INTO security_events (session_id, actor_id, event_json, decision_json) VALUES (?, ?, ?, ?)",
            (
                event.session_id,
                event.actor_id,
                json.dumps(asdict(event), sort_keys=True),
                json.dumps({"action": decision.action.value, "reason": decision.reason, "route": decision.route}, sort_keys=True),
            ),
        )
        self._connection.commit()

    def count(self, session_id: str | None = None) -> int:
        if session_id is None:
            row = self._connection.execute("SELECT COUNT(*) FROM security_events").fetchone()
        else:
            row = self._connection.execute(
                "SELECT COUNT(*) FROM security_events WHERE session_id = ?", (session_id,)
            ).fetchone()
        return int(row[0])

    def close(self) -> None:
        self._connection.close()
