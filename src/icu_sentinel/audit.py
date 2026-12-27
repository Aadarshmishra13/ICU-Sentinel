from datetime import datetime, timezone
from uuid import uuid4

import pandas as pd


class AuditTrail:

    def __init__(self, store=None):
        self.store = store
        self._events = []

        if self.store is not None:
            saved_events = self.store.get_events()
            if not saved_events.empty:
                self._events = saved_events.to_dict("records")

    def record(
        self,
        event_type,
        patient_id=None,
        cycle_minute=None,
        details=None,
    ):
        event = {
            "event_id": str(uuid4()),
            "event_type": event_type,
            "patient_id": patient_id,
            "cycle_minute": cycle_minute,
            "recorded_at": datetime.now(timezone.utc).isoformat(),
            "details": details or {},
        }

        if self.store is not None:
            self.store.save_event(event)

        self._events.append(event)
        return event.copy()

    def get_events(self, patient_id=None):
        events = self._events

        if patient_id is not None:
            events = [
                event for event in events
                if event["patient_id"] == patient_id
            ]

        return pd.DataFrame(events).copy()

    def event_count(self):
        return len(self._events)
