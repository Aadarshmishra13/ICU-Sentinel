
import pandas as pd

from icu_sentinel.freshness import evaluate_freshness


def test_fresh_observation():
    data = pd.DataFrame({
        "patient_id": ["ICU-001"],
        "minute": [10],
    })
    result = evaluate_freshness(data, expected_minute=10)
    assert result.iloc[0]["freshness_status"] == "FRESH"


def test_delayed_observation():
    data = pd.DataFrame({
        "patient_id": ["ICU-001"],
        "minute": [5],
    })
    result = evaluate_freshness(data, expected_minute=10, max_lag_minutes=2)
    assert result.iloc[0]["freshness_status"] == "DELAYED"


def test_patient_with_no_data():
    data = pd.DataFrame({
        "patient_id": ["ICU-001"],
        "minute": [10],
    })
    result = evaluate_freshness(
        data, expected_minute=10,
        patient_ids=["ICU-001", "ICU-002"]
    )
    missing = result[result["patient_id"] == "ICU-002"].iloc[0]
    assert missing["freshness_status"] == "NO_DATA"


def test_future_minute_is_invalid():
    data = pd.DataFrame({
        "patient_id": ["ICU-001"],
        "minute": [12],
    })
    result = evaluate_freshness(data, expected_minute=10)
    assert result.iloc[0]["freshness_status"] == "INVALID"


def test_empty_stream_with_expected_patients():
    data = pd.DataFrame(columns=["patient_id", "minute"])
    result = evaluate_freshness(
        data, expected_minute=10, patient_ids=["ICU-001"]
    )
    assert result.iloc[0]["freshness_status"] == "NO_DATA"
