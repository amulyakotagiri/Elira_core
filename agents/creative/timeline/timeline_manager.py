import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from schemas.timeline_event import TimelineEvent


class TimelineManager:
    """
    Stores story events in chronological order.
    """

    def __init__(self):
        self.events = []

    def add_event(
        self,
        chapter,
        title,
        description="",
        location="",
        characters=None,
        importance="Normal"
    ):

        if characters is None:
            characters = []

        event = TimelineEvent(
            chapter=chapter,
            title=title,
            description=description,
            location=location,
            characters=characters,
            importance=importance
        )

        self.events.append(event)

        self.events.sort(key=lambda event: event.chapter)

        return event

    def get_events(self):
        return self.events

    def get_chapter_events(self, chapter):

        return [
            event
            for event in self.events
            if event.chapter == chapter
        ]