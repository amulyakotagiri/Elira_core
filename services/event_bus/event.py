from datetime import datetime

from services.event_bus.event_type import EventType

class Event:
    """Represents a single event in ELIRA."""

    def __init__(
    self,
    event_type: EventType,
    source: str,
    payload: dict | None = None,
    ):
        self.event_type = event_type
        self.source = source
        self.timestamp = datetime.now()
        self.payload = payload or {}

    def __str__(self):
        return (
        f"Event("
        f"type={self.event_type.value}, "
        f"source={self.source}, "
        f"time={self.timestamp}"
        f")"
    )