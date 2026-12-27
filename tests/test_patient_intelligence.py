import pandas as pd

from icu_sentinel.engine import MonitoringEngine
from icu_sentinel.simulation import generate_icu_dataset
from icu_sentinel.patient_intelligence import build_patient_intelligence


def test_patient_intelligence_combines_monitoring_data():
    engine = MonitoringEngine()
    engine.replay(generate_icu_dataset(duration=5))

    result = build_patient_intelligence(
        engine.get_cycle_history(), "ICU-003"
    )

    assert result["patient_id"] == "ICU-003"
    assert result["monitoring_status"] == "FRESH"
    assert result["data_quality_status"] == "VALID"
    assert len(result["trends"]) == 5
    assert len(result["timeline"]) == 5


def test_patient_intelligence_contains_latest_vitals():
    engine = MonitoringEngine()
    engine.replay(generate_icu_dataset(duration=5))

    result = build_patient_intelligence(
        engine.get_cycle_history(), "ICU-003"
    )

    assert set(result["latest_observations"]) == {
        "heart_rate_bpm",
        "systolic_bp_mmhg",
        "respiratory_rate_min",
        "spo2_percent",
        "temperature_c",
    }


def test_patient_intelligence_filters_alerts_by_patient():
    engine = MonitoringEngine()
    engine.replay(generate_icu_dataset(duration=5))

    alerts = pd.DataFrame([
        {"patient_id": "ICU-003", "alert_type": "TEST_ALERT"},
        {"patient_id": "ICU-001", "alert_type": "OTHER_ALERT"},
    ])

    result = build_patient_intelligence(
        engine.get_cycle_history(),
        "ICU-003",
        active_alerts=alerts,
    )

    assert len(result["active_alerts"]) == 1
    assert result["active_alerts"].iloc[0]["patient_id"] == "ICU-003"


def test_unknown_patient_returns_no_data():
    result = build_patient_intelligence([], "ICU-999")

    assert result["monitoring_status"] == "NO DATA"
    assert result["timeline"].empty
    assert result["trends"].empty
