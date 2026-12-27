
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from icu_sentinel.simulation import (
    generate_icu_dataset,
    simulate_patient_history,
    DEFAULT_PATIENTS
)

def test_default_dataset_size():
    data = generate_icu_dataset()
    assert data["patient_id"].nunique() == 5
    assert len(data) == 150

def test_required_columns_exist():
    data = generate_icu_dataset()
    required = [
        "patient_id", "bed", "minute",
        "heart_rate_bpm", "systolic_bp_mmhg",
        "respiratory_rate_min", "spo2_percent",
        "temperature_c", "scenario", "timestamp",
        "data_source"
    ]
    assert all(column in data.columns for column in required)

def test_simulation_is_reproducible():
    first = simulate_patient_history(DEFAULT_PATIENTS[0], seed=42)
    second = simulate_patient_history(DEFAULT_PATIENTS[0], seed=42)

    for a, b in zip(first, second):
        for key in a:
            if key != "timestamp":
                assert a[key] == b[key]

def test_invalid_duration_rejected():
    try:
        simulate_patient_history(DEFAULT_PATIENTS[0], duration=0)
        assert False, "Expected ValueError"
    except ValueError:
        pass
