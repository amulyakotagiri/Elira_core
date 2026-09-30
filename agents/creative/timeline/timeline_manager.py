import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from schemas.timeline_event import TimelineEvent
from storage.json_storage import JSONStorage
from storage.paths import Paths
from storage.serializer import Serializer


class TimelineManager:
    """
    Stores story events in chronological order.

    Timeline events are persisted per project in:
        data/projects/<project_name>/timeline.json
    """

    def __init__(self):
        self.events = []
        self.current_project = None
        self.storage = JSONStorage()

    def set_project(self, project_name):
        """
        Select the active project and load its timeline.
        """
        self.current_project = project_name
        self.events = []
        self._load()

    def _timeline_file(self):
        """
        Return the timeline persistence file for the active project.
        """
        if not self.current_project:
            return None

        return Paths.project(self.current_project) / "timeline.json"

    def _load(self):
        """
        Load timeline events for the active project.
        """
        path = self._timeline_file()

        if path is None or not self.storage.exists(str(path)):
            return

        data = self.storage.load(str(path))

        if not isinstance(data, list):
            return

        self.events = [
            Serializer.deserialize(event_data, TimelineEvent)
            for event_data in data
        ]

        self.events.sort(key=lambda event: event.chapter)

    def _save(self):
        """
        Save all timeline events for the active project.
        """
        path = self._timeline_file()

        if path is None:
            return

        data = [
            Serializer.serialize(event)
            for event in self.events
        ]

        self.storage.save(str(path), data)

    def add_event(
        self,
        chapter,
        title,
        description="",
        location="",
        characters=None,
        importance="Normal"
    ):
        """
        Add a story event and keep events ordered by chapter.
        """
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

        self._save()

        return event

    def save_event(self, event):
        """
        Persist an existing timeline event.
        """
        if event not in self.events:
            raise ValueError("Timeline event does not exist.")

        self.events.sort(key=lambda item: item.chapter)

        self._save()

        return event

    def get_events(self):
        """
        Return all timeline events in chronological chapter order.
        """
        return self.events

    def get_chapter_events(self, chapter):
        """
        Return all events belonging to a specific chapter.
        """
        return [
            event
            for event in self.events
            if event.chapter == chapter
        ]
