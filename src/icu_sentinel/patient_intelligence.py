import pandas as pd

from icu_sentinel.timeline import build_patient_timeline
from icu_sentinel.trend_analytics import analyse_patient_trends


def build_patient_intelligence(cycle_history, patient_id, active_alerts=None):
    """Combine patient observations, trends, quality and alerts."""

    if active_alerts is None:
        active_alerts = pd.DataFrame()

    timeline = build_patient_timeline(
        cycle_history=cycle_history,
        patient_id=patient_id,
    )

    if timeline.empty:
        return {
            "patient_id": patient_id,
            "monitoring_status": "NO DATA",
            "latest_observations": {},
            "trends": pd.DataFrame(),
            "timeline": timeline,
            "active_alerts": pd.DataFrame(),
        }

    latest = timeline.iloc[-1]

    patient_alerts = pd.DataFrame()

    if not active_alerts.empty and "patient_id" in active_alerts.columns:
        patient_alerts = active_alerts[
            active_alerts["patient_id"] == patient_id
        ].copy()

    return {
        "patient_id": patient_id,
        "monitoring_status": latest.get("freshness_status"),
        "data_quality_status": latest.get("data_quality_status"),
        "latest_observations": {
            column: latest.get(column)
            for column in [
                "heart_rate_bpm",
                "systolic_bp_mmhg",
                "respiratory_rate_min",
                "spo2_percent",
                "temperature_c",
            ]
        },
        "trends": analyse_patient_trends(timeline),
        "timeline": timeline.copy(),
        "active_alerts": patient_alerts,
    }
