from icu_sentinel.audit import AuditTrail
from icu_sentinel.engine import MonitoringEngine
from icu_sentinel.simulation import generate_icu_dataset


def test_audit_trail_records_events():
    audit = AuditTrail()

    event = audit.record(
        event_type="TEST_EVENT",
        patient_id="ICU-001",
        cycle_minute=0,
    )

    assert event["event_type"] == "TEST_EVENT"
    assert audit.event_count() == 1


def test_audit_trail_filters_patient_events():
    audit = AuditTrail()

    audit.record("UPDATE", patient_id="ICU-001")
    audit.record("UPDATE", patient_id="ICU-002")

    events = audit.get_events(patient_id="ICU-001")

    assert len(events) == 1
    assert events.iloc[0]["patient_id"] == "ICU-001"


def test_engine_records_each_monitoring_cycle():
    engine = MonitoringEngine()
    engine.replay(generate_icu_dataset(duration=3))

    events = engine.audit_trail.get_events()

    cycle_events = events[
        events["event_type"] == "MONITORING_CYCLE_PROCESSED"
    ]

    assert len(cycle_events) == 3


def test_engine_records_patient_level_updates():
    engine = MonitoringEngine()
    engine.replay(generate_icu_dataset(duration=3))

    events = engine.audit_trail.get_events()

    patient_events = events[
        events["event_type"] == "PATIENT_MONITORING_UPDATED"
    ]

    assert len(patient_events) == 15
    assert set(patient_events["patient_id"]) == {
        "ICU-001", "ICU-002", "ICU-003", "ICU-004", "ICU-005"
    }
