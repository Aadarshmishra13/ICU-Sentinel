
import pandas as pd
import pytest

from icu_sentinel.alerts import AlertManager


def test_delayed_observation_creates_alert():
    manager = AlertManager()
    freshness = pd.DataFrame([{
        "patient_id": "ICU-001",
        "freshness_status": "DELAYED",
    }])

    manager.process_freshness(freshness)

    assert len(manager.get_active_events()) == 1


def test_duplicate_alert_is_not_created():
    manager = AlertManager()
    freshness = pd.DataFrame([{
        "patient_id": "ICU-001",
        "freshness_status": "DELAYED",
    }])

    manager.process_freshness(freshness)
    manager.process_freshness(freshness)

    assert len(manager.get_active_events()) == 1


def test_alert_acknowledgement():
    manager = AlertManager()
    manager.process_freshness(pd.DataFrame([{
        "patient_id": "ICU-001",
        "freshness_status": "NO_DATA",
    }]))

    event_id = manager.get_active_events().iloc[0]["event_id"]
    manager.acknowledge(event_id)

    assert manager.get_events().iloc[0]["status"] == "ACKNOWLEDGED"


def test_alert_resolution():
    manager = AlertManager()
    manager.process_freshness(pd.DataFrame([{
        "patient_id": "ICU-001",
        "freshness_status": "DELAYED",
    }]))

    event_id = manager.get_active_events().iloc[0]["event_id"]
    manager.resolve(event_id)

    assert manager.get_active_events().empty


def test_unknown_alert_cannot_be_acknowledged():
    manager = AlertManager()

    with pytest.raises(KeyError):
        manager.acknowledge("unknown-event")


def test_delayed_alert_auto_resolves_when_data_recovers():
    manager = AlertManager()

    manager.process_freshness(pd.DataFrame([{
        "patient_id": "ICU-001",
        "freshness_status": "DELAYED",
    }]))

    manager.process_freshness(pd.DataFrame([{
        "patient_id": "ICU-001",
        "freshness_status": "FRESH",
    }]))

    assert manager.get_active_events().empty
    assert manager.get_events().iloc[0]["status"] == "RESOLVED"
    assert manager.get_events().iloc[0]["resolution_reason"] == (
        "Observation freshness recovered"
    )


def test_acknowledged_alert_auto_resolves_after_recovery():
    manager = AlertManager()

    manager.process_freshness(pd.DataFrame([{
        "patient_id": "ICU-001",
        "freshness_status": "DELAYED",
    }]))

    event_id = manager.get_active_events().iloc[0]["event_id"]
    manager.acknowledge(event_id)

    manager.process_freshness(pd.DataFrame([{
        "patient_id": "ICU-001",
        "freshness_status": "FRESH",
    }]))

    event = manager.get_events().iloc[0]

    assert event["status"] == "RESOLVED"
    assert pd.notna(event["acknowledged_at"])
    assert pd.notna(event["resolved_at"])


def test_new_alert_created_if_problem_returns_after_recovery():
    manager = AlertManager()

    delayed = pd.DataFrame([{
        "patient_id": "ICU-001",
        "freshness_status": "DELAYED",
    }])

    fresh = pd.DataFrame([{
        "patient_id": "ICU-001",
        "freshness_status": "FRESH",
    }])

    manager.process_freshness(delayed)
    manager.process_freshness(fresh)
    manager.process_freshness(delayed)

    assert len(manager.get_events()) == 2
    assert len(manager.get_active_events()) == 1
    assert manager.get_active_events().iloc[0]["status"] == "ACTIVE"
