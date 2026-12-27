import pandas as pd

from icu_sentinel.stream import MonitoringStream
from icu_sentinel.simulation import DEFAULT_PATIENTS
from icu_sentinel.audit import AuditTrail
from icu_sentinel.persistence import SQLiteAuditStore


class MonitoringEngine:

    def __init__(
        self,
        stream=None,
        expected_patient_ids=None,
        max_lag_minutes=2,
        database_path=None,
    ):
        self.stream = stream if stream is not None else MonitoringStream()

        self.expected_patient_ids = (
            expected_patient_ids
            if expected_patient_ids is not None
            else [p["patient_id"] for p in DEFAULT_PATIENTS]
        )

        self.max_lag_minutes = max_lag_minutes
        self.current_minute = -1
        self.cycle_history = []

        self.audit_store = (
            SQLiteAuditStore(database_path)
            if database_path is not None
            else None
        )

        self.audit_trail = AuditTrail(store=self.audit_store)
        self.stream.alert_manager.audit_trail = self.audit_trail

    def process_cycle(self, observations, expected_minute):

        if expected_minute <= self.current_minute:
            raise ValueError(
                "Monitoring cycles must advance in chronological order"
            )

        if not isinstance(observations, pd.DataFrame):
            raise TypeError("observations must be a pandas DataFrame")

        self.stream.ingest(observations)

        state = self.stream.get_monitoring_state(
            expected_minute=expected_minute,
            expected_patient_ids=self.expected_patient_ids,
            max_lag_minutes=self.max_lag_minutes,
        )

        self.current_minute = expected_minute

        cycle_record = {
            "minute": expected_minute,
            "observation_count": state["total_observations"],
            "patient_snapshot": state["patient_snapshot"].copy(),
            "freshness": state["freshness"].copy(),
            "active_alerts": state["active_alerts"].copy(),
        }

        self.cycle_history.append(cycle_record)

        self.audit_trail.record(
            event_type="MONITORING_CYCLE_PROCESSED",
            cycle_minute=expected_minute,
            details={
                "observations_received": len(observations),
                "total_observations": state["total_observations"],
                "registered_patients": len(self.expected_patient_ids),
            },
        )

        for _, patient in state["patient_snapshot"].iterrows():
            self.audit_trail.record(
                event_type="PATIENT_MONITORING_UPDATED",
                patient_id=patient["patient_id"],
                cycle_minute=expected_minute,
                details={
                    "monitoring_status": patient.get("freshness_status"),
                    "data_quality_status": patient.get(
                        "data_quality_status"
                    ),
                    "observations": patient.get("observations", 0),
                },
            )

        return cycle_record

    def replay(self, observations, start_minute=None, end_minute=None):

        if not isinstance(observations, pd.DataFrame):
            raise TypeError("observations must be a pandas DataFrame")

        if "minute" not in observations.columns:
            raise ValueError("Observations must contain a minute column")

        if observations.empty:
            return []

        available_minutes = sorted(
            pd.to_numeric(
                observations["minute"], errors="coerce"
            ).dropna().unique()
        )

        if not available_minutes:
            return []

        first_minute = (
            available_minutes[0]
            if start_minute is None
            else start_minute
        )

        last_minute = (
            available_minutes[-1]
            if end_minute is None
            else end_minute
        )

        if first_minute > last_minute:
            raise ValueError("Start minute cannot exceed end minute")

        results = []

        for minute in range(int(first_minute), int(last_minute) + 1):
            cycle_data = observations[
                pd.to_numeric(
                    observations["minute"], errors="coerce"
                ) == minute
            ]

            results.append(
                self.process_cycle(
                    observations=cycle_data,
                    expected_minute=minute,
                )
            )

        return results

    def get_cycle_history(self):
        return list(self.cycle_history)

    def get_latest_state(self):
        if not self.cycle_history:
            return None

        return self.cycle_history[-1]
