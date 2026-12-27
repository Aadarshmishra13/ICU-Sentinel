import pandas as pd


VITAL_COLUMNS = {
    "heart_rate_bpm": "Heart Rate",
    "systolic_bp_mmhg": "Systolic Blood Pressure",
    "respiratory_rate_min": "Respiratory Rate",
    "spo2_percent": "Oxygen Saturation",
    "temperature_c": "Temperature",
}


def analyse_patient_trends(timeline):
    """Calculate descriptive vital-sign trends for one patient."""

    if not isinstance(timeline, pd.DataFrame):
        raise TypeError("timeline must be a pandas DataFrame")

    if timeline.empty:
        return pd.DataFrame()

    required = {"minute", *VITAL_COLUMNS.keys()}
    missing = required - set(timeline.columns)

    if missing:
        raise ValueError(
            f"Missing required columns: {sorted(missing)}"
        )

    data = timeline.sort_values("minute")
    results = []

    for column, label in VITAL_COLUMNS.items():
        values = pd.to_numeric(
            data[column], errors="coerce"
        ).dropna()

        if len(values) < 2:
            continue

        first_value = float(values.iloc[0])
        latest_value = float(values.iloc[-1])
        change = latest_value - first_value

        results.append({
            "vital_sign": label,
            "starting_value": first_value,
            "latest_value": latest_value,
            "absolute_change": round(change, 2),
            "observation_count": len(values),
            "start_minute": int(data.loc[values.index[0], "minute"]),
            "end_minute": int(data.loc[values.index[-1], "minute"]),
            "trend_direction": (
                "INCREASING" if change > 0
                else "DECREASING" if change < 0
                else "UNCHANGED"
            ),
        })

    return pd.DataFrame(results)
