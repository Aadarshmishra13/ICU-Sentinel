import hashlib
import json
import sqlite3
from pathlib import Path


class SQLiteAuditStore:

    def __init__(self, database_path="data/icu_sentinel_audit.db"):
        self.database_path = Path(database_path)
        self.database_path.parent.mkdir(parents=True, exist_ok=True)
        self._initialise()

    def _connect(self):
        return sqlite3.connect(self.database_path)

    def _initialise(self):
        with self._connect() as connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS audit_events (
                    event_id TEXT PRIMARY KEY,
                    event_type TEXT NOT NULL,
                    patient_id TEXT,
                    cycle_minute INTEGER,
                    recorded_at TEXT NOT NULL,
                    details TEXT NOT NULL,
                    previous_hash TEXT,
                    event_hash TEXT
                )
            """)

            columns = {
                row[1]
                for row in connection.execute(
                    "PRAGMA table_info(audit_events)"
                ).fetchall()
            }

            if "previous_hash" not in columns:
                connection.execute(
                    "ALTER TABLE audit_events ADD COLUMN previous_hash TEXT"
                )

            if "event_hash" not in columns:
                connection.execute(
                    "ALTER TABLE audit_events ADD COLUMN event_hash TEXT"
                )

    @staticmethod
    def _calculate_hash(event, previous_hash):
        payload = {
            "event_id": event["event_id"],
            "event_type": event["event_type"],
            "patient_id": event["patient_id"],
            "cycle_minute": event["cycle_minute"],
            "recorded_at": event["recorded_at"],
            "details": event["details"],
            "previous_hash": previous_hash,
        }

        canonical = json.dumps(
            payload,
            sort_keys=True,
            separators=(",", ":"),
        )

        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()

    def save_event(self, event):
        with self._connect() as connection:
            previous = connection.execute(
                "SELECT event_hash FROM audit_events ORDER BY rowid DESC LIMIT 1"
            ).fetchone()

            previous_hash = previous[0] if previous else None
            event_hash = self._calculate_hash(event, previous_hash)

            connection.execute("""
                INSERT INTO audit_events (
                    event_id,
                    event_type,
                    patient_id,
                    cycle_minute,
                    recorded_at,
                    details,
                    previous_hash,
                    event_hash
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                event["event_id"],
                event["event_type"],
                event["patient_id"],
                event["cycle_minute"],
                event["recorded_at"],
                json.dumps(event["details"], sort_keys=True),
                previous_hash,
                event_hash,
            ))

        return {
            "previous_hash": previous_hash,
            "event_hash": event_hash,
        }

    def get_events(self, patient_id=None):
        with self._connect() as connection:
            if patient_id is None:
                rows = connection.execute(
                    "SELECT * FROM audit_events ORDER BY rowid"
                ).fetchall()
            else:
                rows = connection.execute(
                    "SELECT * FROM audit_events WHERE patient_id = ? ORDER BY rowid",
                    (patient_id,),
                ).fetchall()

        columns = [
            "event_id",
            "event_type",
            "patient_id",
            "cycle_minute",
            "recorded_at",
            "details",
            "previous_hash",
            "event_hash",
        ]

        import pandas as pd
        result = pd.DataFrame(rows, columns=columns)

        if not result.empty:
            result["details"] = result["details"].apply(json.loads)

        return result

    def verify_integrity(self):
        events = self.get_events()

        if events.empty:
            return True

        expected_previous_hash = None

        for _, event in events.iterrows():
            if event["previous_hash"] != expected_previous_hash:
                return False

            expected_hash = self._calculate_hash(
                event.to_dict(),
                expected_previous_hash,
            )

            if event["event_hash"] != expected_hash:
                return False

            expected_previous_hash = event["event_hash"]

        return True

    def event_count(self):
        with self._connect() as connection:
            return connection.execute(
                "SELECT COUNT(*) FROM audit_events"
            ).fetchone()[0]
