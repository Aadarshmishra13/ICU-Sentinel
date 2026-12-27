from icu_sentinel.engine import MonitoringEngine
from icu_sentinel.simulation import generate_icu_dataset, DEFAULT_PATIENTS
from icu_sentinel.command_center import build_command_center


def test_command_center_includes_all_registered_patients():
    engine = MonitoringEngine()
    engine.replay(generate_icu_dataset(duration=5))

    patient_ids = [p["patient_id"] for p in DEFAULT_PATIENTS]

    result = build_command_center(
        engine.get_cycle_history(),
        patient_ids,
        engine.stream.alert_manager.get_active_events(),
    )

    assert result["total_patients"] == 5
    assert len(result["overview"]) == 5


def test_command_center_includes_all_latest_vitals():
    engine = MonitoringEngine()
    engine.replay(generate_icu_dataset(duration=5))

    result = build_command_center(
        engine.get_cycle_history(),
        ["ICU-003"],
    )

    overview = result["overview"]

    assert overview.iloc[0]["heart_rate_bpm"] is not None
    assert overview.iloc[0]["spo2_percent"] is not None


def test_command_center_provides_patient_detail_views():
    engine = MonitoringEngine()
    engine.replay(generate_icu_dataset(duration=3))

    result = build_command_center(
        engine.get_cycle_history(),
        ["ICU-001", "ICU-003"],
    )

    assert "ICU-001" in result["patient_details"]
    assert "ICU-003" in result["patient_details"]


def test_command_center_handles_patients_without_observations():
    result = build_command_center(
        cycle_history=[],
        patient_ids=["ICU-999"],
    )

    assert result["overview"].iloc[0]["monitoring_status"] == "NO DATA"
