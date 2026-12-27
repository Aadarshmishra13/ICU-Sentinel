
import pandas as pd

from icu_sentinel.validation import validate_observations
from icu_sentinel.trends import analyse_patient_trends


VITAL_COLUMNS = [
    "heart_rate_bpm",
    "systolic_bp_mmhg",
    "respiratory_rate_min",
    "spo2_percent",
    "temperature_c"
]


def build_monitoring_snapshot(data):
    """
    Build a patient-wise monitoring snapshot.

    This module reports observations, trends and data quality.
    It does not diagnose sepsis or calculate clinical risk.
    """

    if data.empty:
        return pd.DataFrame()

    trends = analyse_patient_trends(data)
    snapshots = []

    for patient_id, group in data.groupby("patient_id"):
        group = group.sort_values("minute")
        latest = group.iloc[-1]

        quality = validate_observations(group)

        trend = trends[
            trends["patient_id"] == patient_id
        ]

        record = {
            "patient_id": patient_id,
            "bed": latest.get("bed", "Not specified"),
            "scenario": latest.get("scenario", "unknown"),
            "latest_minute": latest["minute"],
            "latest_timestamp": latest["timestamp"],
            "observations": len(group),
            "data_quality_status": (
                "VALID" if quality["validation_passed"]
                else "REVIEW REQUIRED"
            ),
            "data_quality_issues": (
                quality.get("missing_values", 0)
                + quality.get("duplicate_records", 0)
                + quality.get("invalid_timestamps", 0)
                + len(quality.get("missing_columns", []))
            )
        }

        for vital in VITAL_COLUMNS:
            record[vital] = latest[vital]

        if not trend.empty:
            for column in trend.columns:
                if column.endswith("_change"):
                    record[column] = trend.iloc[0][column]

        snapshots.append(record)

    return pd.DataFrame(snapshots)
