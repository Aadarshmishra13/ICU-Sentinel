
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from icu_sentinel.simulation import generate_icu_dataset
from icu_sentinel.validation import validate_observations

def test_clean_dataset_passes():
    data = generate_icu_dataset()
    report = validate_observations(data)
    assert report["validation_passed"] is True

def test_missing_values_detected():
    data = generate_icu_dataset()
    data.loc[0, "heart_rate_bpm"] = None
    report = validate_observations(data)
    assert report["missing_values"] > 0
    assert report["validation_passed"] is False

def test_duplicate_records_detected():
    data = generate_icu_dataset()
    data = pd.concat([data, data.iloc[[0]]], ignore_index=True)
    report = validate_observations(data)
    assert report["duplicate_records"] == 1
    assert report["validation_passed"] is False

def test_missing_column_detected():
    data = generate_icu_dataset().drop(columns=["heart_rate_bpm"])
    report = validate_observations(data)
    assert report["schema_valid"] is False
    assert report["validation_passed"] is False

def test_invalid_timestamp_detected():
    data = generate_icu_dataset()
    data["timestamp"] = data["timestamp"].astype("object")
    data.loc[0, "timestamp"] = "invalid_timestamp"
    report = validate_observations(data)
    assert report["invalid_timestamps"] == 1
    assert report["validation_passed"] is False
