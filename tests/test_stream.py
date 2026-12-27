
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import pandas as pd

from icu_sentinel.simulation import generate_icu_dataset
from icu_sentinel.stream import MonitoringStream


def test_stream_starts_empty():
    stream = MonitoringStream()
    assert stream.observation_count() == 0
    assert stream.get_snapshot().empty


def test_stream_accepts_observations():
    data = generate_icu_dataset()
    stream = MonitoringStream()

    stream.ingest(data.iloc[:5])

    assert stream.observation_count() == 5


def test_snapshot_updates_after_new_observations():
    data = generate_icu_dataset()
    stream = MonitoringStream()

    stream.ingest(data[data["minute"] == 0])
    first_snapshot = stream.get_snapshot()

    stream.ingest(data[data["minute"] == 1])
    second_snapshot = stream.get_snapshot()

    assert (first_snapshot["latest_minute"] == 0).all()
    assert (second_snapshot["latest_minute"] == 1).all()


def test_stream_preserves_patient_history():
    data = generate_icu_dataset()
    stream = MonitoringStream()

    for minute in range(5):
        stream.ingest(data[data["minute"] == minute])

    assert stream.observation_count() == 25
    assert stream.get_history()["patient_id"].nunique() == 5


def test_stream_rejects_non_dataframe_input():
    stream = MonitoringStream()

    try:
        stream.ingest([{"patient_id": "ICU-001"}])
        assert False, "Expected TypeError"
    except TypeError:
        pass

def test_monitoring_state_includes_expected_patient_with_no_observations():
    from icu_sentinel.simulation import generate_icu_dataset, DEFAULT_PATIENTS
    from icu_sentinel.stream import MonitoringStream

    data = generate_icu_dataset(duration=3)
    data = data[data["patient_id"] != "ICU-005"]

    stream = MonitoringStream()
    stream.ingest(data)

    expected_ids = [p["patient_id"] for p in DEFAULT_PATIENTS]

    state = stream.get_monitoring_state(
        expected_minute=2,
        expected_patient_ids=expected_ids,
    )

    patient = state["patient_snapshot"].set_index("patient_id").loc["ICU-005"]

    assert patient["freshness_status"] == "NO_DATA"
    assert patient["data_quality_status"] == "NO DATA"
    assert patient["observations"] == 0
