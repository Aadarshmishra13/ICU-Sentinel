import pandas as pd


def build_patient_timeline(cycle_history, patient_id):
    """Build a chronological monitoring timeline for one patient."""

    records = []

    for cycle in cycle_history:
        snapshot = cycle["patient_snapshot"]

        patient_rows = snapshot[
            snapshot["patient_id"] == patient_id
        ]

        if patient_rows.empty:
            continue

        patient = patient_rows.iloc[0]

        records.append({
            "minute": cycle["minute"],
            "patient_id": patient_id,
            "heart_rate_bpm": patient.get("heart_rate_bpm"),
            "systolic_bp_mmhg": patient.get("systolic_bp_mmhg"),
            "respiratory_rate_min": patient.get("respiratory_rate_min"),
            "spo2_percent": patient.get("spo2_percent"),
            "temperature_c": patient.get("temperature_c"),
            "freshness_status": patient.get("freshness_status"),
            "data_quality_status": patient.get("data_quality_status"),
        })

    return pd.DataFrame(records)
