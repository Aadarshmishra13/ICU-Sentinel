
import pandas as pd

def analyse_patient_trends(data):
    if data.empty:
        return pd.DataFrame()

    metrics = [
        "heart_rate_bpm",
        "systolic_bp_mmhg",
        "respiratory_rate_min",
        "spo2_percent",
        "temperature_c"
    ]

    results = []

    for patient_id, group in data.groupby("patient_id"):
        group = group.sort_values("minute")

        first = group.iloc[0]
        last = group.iloc[-1]

        record = {
            "patient_id": patient_id,
            "scenario": last.get("scenario", "unknown")
        }

        for metric in metrics:
            record[f"{metric}_change"] = round(
                float(last[metric]) - float(first[metric]), 2
            )

        results.append(record)

    return pd.DataFrame(results)
