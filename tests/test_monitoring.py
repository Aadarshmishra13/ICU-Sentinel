
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from icu_sentinel.simulation import generate_icu_dataset
from icu_sentinel.monitoring import build_monitoring_snapshot


def test_monitoring_returns_all_patients():
    data = generate_icu_dataset()
    snapshot = build_monitoring_snapshot(data)

    assert len(snapshot) == 5
    assert snapshot["patient_id"].nunique() == 5


def test_latest_observations_are_selected():
    data = generate_icu_dataset(duration=30)
    snapshot = build_monitoring_snapshot(data)

    assert (snapshot["latest_minute"] == 29).all()


def test_clean_patients_have_valid_data_status():
    data = generate_icu_dataset()
    snapshot = build_monitoring_snapshot(data)

    assert (snapshot["data_quality_status"] == "VALID").all()


def test_empty_dataset_returns_empty_snapshot():
    data = generate_icu_dataset().iloc[0:0]
    snapshot = build_monitoring_snapshot(data)

    assert snapshot.empty


def test_missing_observation_is_flagged():
    data = generate_icu_dataset()
    data.loc[0, "heart_rate_bpm"] = None

    snapshot = build_monitoring_snapshot(data)
    patient = snapshot[
        snapshot["patient_id"] == "ICU-001"
    ].iloc[0]

    assert patient["data_quality_status"] == "REVIEW REQUIRED"
