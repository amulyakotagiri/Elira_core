from typing import Callable

from foundation.base_services import BaseService
from services.event_bus import event_type
from services.event_bus import event
from services.event_bus.event import Event
from services.event_bus.event_type import EventType


class EventBus(BaseService):
    """Handles publish-subscribe communication inside ELIRA."""

    def __init__(self):
        self._running = False
        self._subscribers = {}

    def start(self):
        self._running = True 
    def stop(self):
        self._running = False
    def status(self):
        return "RUNNING" if self._running else "STOPPED"
    
    def subscribe(
        self,
        event_type: EventType,
        callback: Callable[[Event], None],
):
        """Subscribe to a specific event type."""

        if event_type not in self._subscribers:
            self._subscribers[event_type] = []

        if callback not in self._subscribers[event_type]:
              self._subscribers[event_type].append(callback)

    def unsubscribe(
    self,
    event_type: EventType,
    callback: Callable[[Event], None],
):
        """Unsubscribe from a specific event type."""

        if event_type not in self._subscribers:
            return

        if callback in self._subscribers[event_type]:
            self._subscribers[event_type].remove(callback)

        if not self._subscribers[event_type]:
            del self._subscribers[event_type]

    def publish(self, event: Event):
        """Publish an event to all subscribers."""

        if event.event_type not in self._subscribers:
            return

        for callback in self._subscribers[event.event_type]:
            callback(event)

    def list_subscribers(self):
        """Return all subscribers."""

        return self._subscribers