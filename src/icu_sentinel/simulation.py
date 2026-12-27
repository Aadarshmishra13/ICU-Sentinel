
from datetime import datetime, timezone
import numpy as np
import pandas as pd

DEFAULT_PATIENTS = [
    {"patient_id": "ICU-001", "bed": "Bed 01", "scenario": "stable"},
    {"patient_id": "ICU-002", "bed": "Bed 02", "scenario": "stable"},
    {"patient_id": "ICU-003", "bed": "Bed 03", "scenario": "rising_trend"},
    {"patient_id": "ICU-004", "bed": "Bed 04", "scenario": "rising_trend"},
    {"patient_id": "ICU-005", "bed": "Bed 05", "scenario": "stable"},
]

def simulate_patient_history(patient, duration=30, seed=None):
    if duration < 1:
        raise ValueError("Duration must be at least one minute.")

    rng = np.random.default_rng(seed)
    records = []
    start_time = datetime.now(timezone.utc)

    for minute in range(duration):
        worsening = patient["scenario"] == "rising_trend"
        progress = minute / max(duration - 1, 1) if worsening else 0

        records.append({
            "patient_id": patient["patient_id"],
            "bed": patient["bed"],
            "minute": minute,
            "heart_rate_bpm": round(
                (80 + 20 * progress) + rng.normal(0, 2)
            ) if worsening else round(80 + rng.normal(0, 2)),
            "systolic_bp_mmhg": round(
                (120 - 18 * progress) + rng.normal(0, 2)
            ) if worsening else round(120 + rng.normal(0, 2)),
            "respiratory_rate_min": round(
                (17 + 7 * progress) + rng.normal(0, 1)
            ) if worsening else round(17 + rng.normal(0, 1)),
            "spo2_percent": round(
                (98 - 3 * progress) + rng.normal(0, 0.5)
            ) if worsening else round(98 + rng.normal(0, 0.5)),
            "temperature_c": round(
                (36.8 + 1.0 * progress) + rng.normal(0, 0.1), 1
            ) if worsening else round(36.8 + rng.normal(0, 0.1), 1),
            "scenario": patient["scenario"],
            "timestamp": start_time + pd.Timedelta(minutes=minute),
            "data_source": "synthetic"
        })

    return records

def generate_icu_dataset(patients=None, duration=30):
    patients = patients or DEFAULT_PATIENTS
    records = []

    for index, patient in enumerate(patients):
        records.extend(
            simulate_patient_history(
                patient, duration=duration, seed=42 + index
            )
        )

    return pd.DataFrame(records)
