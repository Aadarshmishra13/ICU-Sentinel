from datetime import datetime, timezone
from uuid import uuid4
import pandas as pd


class AlertManager:

    def __init__(self, audit_trail=None):
        self._events = []
        self.audit_trail = audit_trail

    def _audit(self, event_type, event, cycle_minute=None):
        if self.audit_trail is not None:
            self.audit_trail.record(
                event_type=event_type,
                patient_id=event["patient_id"],
                cycle_minute=cycle_minute,
                details={
                    "event_id": event["event_id"],
                    "alert_type": event["alert_type"],
                    "status": event["status"],
                },
            )

    def process_freshness(self, freshness, cycle_minute=None):

        alert_types = {
            "DELAYED": "OBSERVATION_DELAYED",
            "NO_DATA": "OBSERVATIONS_MISSING",
            "INVALID": "INVALID_OBSERVATION_TIMING",
        }

        for _, row in freshness.iterrows():
            patient_id = row["patient_id"]
            status = row["freshness_status"]

            if status == "FRESH":
                for event in self._events:
                    if (
                        event["patient_id"] == patient_id
                        and event["alert_type"] in alert_types.values()
                        and event["status"] in {"ACTIVE", "ACKNOWLEDGED"}
                    ):
                        event["status"] = "RESOLVED"
                        event["resolved_at"] = datetime.now(
                            timezone.utc
                        ).isoformat()
                        event["resolution_reason"] = (
                            "Observation freshness recovered"
                        )
                        self._audit("ALERT_RESOLVED", event, cycle_minute)
                continue

            alert_type = alert_types.get(status)

            if alert_type is None:
                continue

            existing = [
                event for event in self._events
                if event["patient_id"] == patient_id
                and event["alert_type"] == alert_type
                and event["status"] in {"ACTIVE", "ACKNOWLEDGED"}
            ]

            if existing:
                continue

            event = {
                "event_id": str(uuid4()),
                "patient_id": patient_id,
                "alert_type": alert_type,
                "status": "ACTIVE",
                "created_at": datetime.now(timezone.utc).isoformat(),
                "acknowledged_at": None,
                "resolved_at": None,
                "resolution_reason": None,
                "description": f"Observation freshness status: {status}",
            }

            self._events.append(event)
            self._audit("ALERT_CREATED", event, cycle_minute)

    def acknowledge(self, event_id, cycle_minute=None):
        event = self._get_event(event_id)

        if event["status"] != "ACTIVE":
            raise ValueError("Only active alerts can be acknowledged")

        event["status"] = "ACKNOWLEDGED"
        event["acknowledged_at"] = datetime.now(timezone.utc).isoformat()
        self._audit("ALERT_ACKNOWLEDGED", event, cycle_minute)

    def resolve(self, event_id, cycle_minute=None):
        event = self._get_event(event_id)

        if event["status"] == "RESOLVED":
            raise ValueError("Alert is already resolved")

        event["status"] = "RESOLVED"
        event["resolved_at"] = datetime.now(timezone.utc).isoformat()
        event["resolution_reason"] = "Manually resolved"
        self._audit("ALERT_RESOLVED", event, cycle_minute)

    def _get_event(self, event_id):
        for event in self._events:
            if event["event_id"] == event_id:
                return event

        raise KeyError(f"Alert not found: {event_id}")

    def get_events(self):
        return pd.DataFrame(self._events).copy()

    def get_active_events(self):
        return pd.DataFrame([
            event for event in self._events
            if event["status"] in {"ACTIVE", "ACKNOWLEDGED"}
        ]).copy()
