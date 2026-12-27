
import pandas as pd


def evaluate_freshness(
    data: pd.DataFrame,
    expected_minute: int,
    max_lag_minutes: int = 2,
    patient_ids=None,
) -> pd.DataFrame:

    if expected_minute < 0 or max_lag_minutes < 0:
        raise ValueError("Minute values must be non-negative")

    if not isinstance(data, pd.DataFrame):
        raise TypeError("data must be a pandas DataFrame")

    required = {"patient_id", "minute"}
    if not required.issubset(data.columns):
        raise ValueError(
            f"Missing required columns: {sorted(required - set(data.columns))}"
        )

    if patient_ids is None:
        patient_ids = data["patient_id"].dropna().unique().tolist()

    results = []

    for patient_id in patient_ids:
        group = data[data["patient_id"] == patient_id]
        minutes = pd.to_numeric(group["minute"], errors="coerce").dropna()

        if group.empty:
            latest_minute = None
            lag = None
            status = "NO_DATA"
        elif minutes.empty:
            latest_minute = None
            lag = None
            status = "INVALID"
        else:
            latest_minute = int(minutes.max())
            lag = expected_minute - latest_minute

            if lag < 0:
                status = "INVALID"
            elif lag > max_lag_minutes:
                status = "DELAYED"
            else:
                status = "FRESH"

        results.append({
            "patient_id": patient_id,
            "latest_minute": latest_minute,
            "lag_minutes": lag,
            "freshness_status": status,
        })

    return pd.DataFrame(results)
