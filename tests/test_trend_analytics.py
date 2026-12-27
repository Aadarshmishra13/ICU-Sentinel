import pandas as pd
import pytest

from icu_sentinel.trend_analytics import analyse_patient_trends


def sample_timeline():
    return pd.DataFrame({
        "minute": [0, 1, 2],
        "heart_rate_bpm": [80, 85, 90],
        "systolic_bp_mmhg": [120, 115, 110],
        "respiratory_rate_min": [16, 18, 20],
        "spo2_percent": [99, 98, 97],
        "temperature_c": [36.5, 36.8, 37.1],
    })


def test_all_five_vital_trends_are_calculated():
    result = analyse_patient_trends(sample_timeline())
    assert len(result) == 5


def test_increasing_heart_rate_is_identified():
    result = analyse_patient_trends(sample_timeline())
    heart_rate = result[result["vital_sign"] == "Heart Rate"].iloc[0]

    assert heart_rate["absolute_change"] == 10
    assert heart_rate["trend_direction"] == "INCREASING"


def test_decreasing_blood_pressure_is_identified():
    result = analyse_patient_trends(sample_timeline())
    bp = result[
        result["vital_sign"] == "Systolic Blood Pressure"
    ].iloc[0]

    assert bp["absolute_change"] == -10
    assert bp["trend_direction"] == "DECREASING"


def test_empty_timeline_returns_empty_dataframe():
    result = analyse_patient_trends(pd.DataFrame())
    assert result.empty


def test_invalid_input_type_is_rejected():
    with pytest.raises(TypeError):
        analyse_patient_trends([])


def test_missing_columns_are_rejected():
    with pytest.raises(ValueError):
        analyse_patient_trends(pd.DataFrame({"minute": [0, 1]}))
