
import sqlite3
import pytest

from icu_sentinel.audit import AuditTrail
from icu_sentinel.persistence import SQLiteAuditStore


def test_audit_events_survive_trail_reinitialization(tmp_path):
    database = tmp_path / "audit.db"
    store = SQLiteAuditStore(database)
    audit = AuditTrail(store=store)

    audit.record(
        event_type="ALERT_CREATED",
        patient_id="ICU-001",
        cycle_minute=15,
        details={"status": "ACTIVE"},
    )

    restored_audit = AuditTrail(store=SQLiteAuditStore(database))
    events = restored_audit.get_events()

    assert len(events) == 1
    assert events.iloc[0]["patient_id"] == "ICU-001"


def test_duplicate_event_id_is_rejected(tmp_path):
    database = tmp_path / "duplicate.db"
    store = SQLiteAuditStore(database)
    audit = AuditTrail(store=store)

    event = audit.record(
        event_type="ALERT_CREATED",
        patient_id="ICU-001",
        cycle_minute=15,
        details={"status": "ACTIVE"},
    )

    with pytest.raises(sqlite3.IntegrityError):
        store.save_event(event)

    assert store.event_count() == 1


def test_hash_chain_integrity_and_tamper_detection(tmp_path):
    database = tmp_path / "integrity.db"
    store = SQLiteAuditStore(database)
    audit = AuditTrail(store=store)

    for minute in range(3):
        audit.record(
            event_type="MONITORING_CYCLE_PROCESSED",
            patient_id="ICU-001",
            cycle_minute=minute,
            details={"status": "VALID"},
        )

    assert store.verify_integrity() is True

    with sqlite3.connect(database) as connection:
        connection.execute(
            "UPDATE audit_events SET details = ? WHERE cycle_minute = 1",
            ('{"status": "MODIFIED"}',),
        )

    assert store.verify_integrity() is False
