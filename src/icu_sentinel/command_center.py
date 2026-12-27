import pandas as pd

from icu_sentinel.patient_intelligence import (
    build_patient_intelligence,
)


def build_command_center(
    cycle_history,
    patient_ids,
    active_alerts=None,
):
    """Aggregate registered ICU patients into one command-centre view."""

    if active_alerts is None:
        active_alerts = pd.DataFrame()

    patient_details = {}
    overview_records = []

    for patient_id in patient_ids:
        intelligence = build_patient_intelligence(
            cycle_history=cycle_history,
            patient_id=patient_id,
            active_alerts=active_alerts,
        )

        patient_details[patient_id] = intelligence

        overview_records.append({
            "patient_id": patient_id,
            "monitoring_status": intelligence["monitoring_status"],
            "data_quality_status": intelligence.get(
                "data_quality_status", "NO DATA"
            ),
            **intelligence["latest_observations"],
            "active_alert_count": len(
                intelligence["active_alerts"]
            ),
        })

    overview = pd.DataFrame(overview_records)

    return {
        "overview": overview,
        "patient_details": patient_details,
        "total_patients": len(patient_ids),
        "total_active_alerts": len(active_alerts),
    }
