
import pandas as pd
import pytest

from icu_sentinel.engine import MonitoringEngine
from icu_sentinel.simulation import generate_icu_dataset


def test_engine_replays_all_monitoring_cycles():
    data = generate_icu_dataset(duration=10)
    engine = MonitoringEngine()

    cycles = engine.replay(data)

    assert len(cycles) == 10
    assert engine.current_minute == 9


def test_engine_accumulates_observations():
    data = generate_icu_dataset(duration=10)
    engine = MonitoringEngine()

    engine.replay(data)

    assert engine.stream.observation_count() == 50


def test_engine_final_state_includes_all_registered_patients():
    data = generate_icu_dataset(duration=5)
    engine = MonitoringEngine()

    engine.replay(data)

    state = engine.get_latest_state()
    patient_ids = set(state["patient_snapshot"]["patient_id"])

    assert len(patient_ids) == 5
    assert patient_ids == {
        "ICU-001", "ICU-002", "ICU-003", "ICU-004", "ICU-005"
    }


def test_engine_rejects_out_of_order_cycles():
    engine = MonitoringEngine()
    data = generate_icu_dataset(duration=1)

    engine.process_cycle(data, expected_minute=5)

    with pytest.raises(ValueError, match="chronological order"):
        engine.process_cycle(data, expected_minute=4)


def test_engine_rejects_non_dataframe_input():
    engine = MonitoringEngine()

    with pytest.raises(TypeError):
        engine.process_cycle([], expected_minute=0)
