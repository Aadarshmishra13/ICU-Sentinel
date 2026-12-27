
import pandas as pd

from icu_sentinel.monitoring import build_monitoring_snapshot
from icu_sentinel.freshness import evaluate_freshness
from icu_sentinel.alerts import AlertManager
from icu_sentinel.simulation import DEFAULT_PATIENTS


class MonitoringStream:

    def __init__(self, patient_registry=None):
        self._history = pd.DataFrame()
        self.alert_manager = AlertManager()

        registry = DEFAULT_PATIENTS if patient_registry is None else patient_registry
        self.patient_registry = {
            patient["patient_id"]: patient.copy()
            for patient in registry
        }

    def ingest(self, observations: pd.DataFrame):
        if not isinstance(observations, pd.DataFrame):
            raise TypeError("observations must be a pandas DataFrame")

        if observations.empty:
            return

        self._history = pd.concat(
            [self._history, observations.copy()],
            ignore_index=True
        )

    def get_history(self):
        return self._history.copy()

    def get_snapshot(self):
        return build_monitoring_snapshot(self._history)

    def observation_count(self):
        return len(self._history)

    def get_monitoring_state(
        self,
        expected_minute: int,
        expected_patient_ids: list,
        max_lag_minutes: int = 2,
    ):
        freshness = evaluate_freshness(
            data=self._history,
            expected_minute=expected_minute,
            max_lag_minutes=max_lag_minutes,
            patient_ids=expected_patient_ids,
        )

        self.alert_manager.process_freshness(
            freshness,
            cycle_minute=expected_minute,
        )

        snapshot = self.get_snapshot()

        if not snapshot.empty:
            snapshot = snapshot.set_index("patient_id")
        else:
            snapshot = pd.DataFrame()
            snapshot.index.name = "patient_id"

        for _, row in freshness.iterrows():
            patient_id = row["patient_id"]
            registered = self.patient_registry.get(patient_id, {})

            if patient_id not in snapshot.index:
                snapshot.loc[patient_id, "bed"] = registered.get("bed", "Unknown")
                snapshot.loc[patient_id, "scenario"] = registered.get("scenario", "unknown")
                snapshot.loc[patient_id, "latest_minute"] = None
                snapshot.loc[patient_id, "latest_timestamp"] = None
                snapshot.loc[patient_id, "observations"] = 0
                snapshot.loc[patient_id, "data_quality_status"] = "NO DATA"
                snapshot.loc[patient_id, "data_quality_issues"] = 1

            snapshot.loc[patient_id, "freshness_status"] = row["freshness_status"]

        snapshot = snapshot.reset_index()

        return {
            "patient_snapshot": snapshot,
            "freshness": freshness,
            "active_alerts": self.alert_manager.get_active_events(),
            "total_observations": self.observation_count(),
        }
