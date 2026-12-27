
import pandas as pd

REQUIRED_COLUMNS = [
    "patient_id", "minute", "heart_rate_bpm",
    "systolic_bp_mmhg", "respiratory_rate_min",
    "spo2_percent", "temperature_c",
    "timestamp", "data_source"
]

def validate_observations(data):
    report = {}

    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in data.columns
    ]

    report["schema_valid"] = len(missing_columns) == 0
    report["missing_columns"] = missing_columns

    if missing_columns:
        report["validation_passed"] = False
        return report

    report["missing_values"] = int(
        data[REQUIRED_COLUMNS].isnull().sum().sum()
    )

    report["duplicate_records"] = int(
        data.duplicated(
            subset=["patient_id", "minute"]
        ).sum()
    )

    timestamps = pd.to_datetime(
        data["timestamp"], errors="coerce", utc=True, format="mixed"
    )

    report["invalid_timestamps"] = int(timestamps.isna().sum())

    ordering_results = []

    for _, group in data.assign(
        _timestamp=timestamps
    ).groupby("patient_id"):

        ordered = group.sort_values("minute")["_timestamp"]

        ordering_results.append(
            ordered.notna().all()
            and ordered.is_monotonic_increasing
        )

    report["timestamp_order_valid"] = (
        all(ordering_results) if ordering_results else True
    )

    report["source_identified"] = bool(
        data["data_source"].notna().all()
        and data["data_source"].astype(str).str.strip().ne("").all()
    )

    report["validation_passed"] = all([
        report["missing_values"] == 0,
        report["duplicate_records"] == 0,
        report["invalid_timestamps"] == 0,
        report["timestamp_order_valid"],
        report["source_identified"]
    ])

    return report
