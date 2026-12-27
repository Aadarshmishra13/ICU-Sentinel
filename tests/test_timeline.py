import pandas as pd

from icu_sentinel.engine import MonitoringEngine
from icu_sentinel.simulation import generate_icu_dataset
from icu_sentinel.timeline import build_patient_timeline


def test_patient_timeline_contains_all_monitoring_cycles():
    engine = MonitoringEngine()
    engine.replay(generate_icu_dataset(duration=10))

    timeline = build_patient_timeline(
        engine.get_cycle_history(), "ICU-003"
    )

    assert len(timeline) == 10
    assert timeline["minute"].is_monotonic_increasing


def test_patient_timeline_contains_required_vitals():
    engine = MonitoringEngine()
    engine.replay(generate_icu_dataset(duration=5))

    timeline = build_patient_timeline(
        engine.get_cycle_history(), "ICU-003"
    )

    required = {
        "heart_rate_bpm",
        "systolic_bp_mmhg",
        "respiratory_rate_min",
        "spo2_percent",
        "temperature_c",
    }

    assert required.issubset(timeline.columns)


def test_unknown_patient_returns_empty_timeline():
    engine = MonitoringEngine()
    engine.replay(generate_icu_dataset(duration=3))

    timeline = build_patient_timeline(
        engine.get_cycle_history(), "ICU-999"
    )

    assert isinstance(timeline, pd.DataFrame)
    assert timeline.empty
