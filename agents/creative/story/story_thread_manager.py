import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from schemas.story_thread import StoryThread
from storage.json_storage import JSONStorage
from storage.paths import Paths
from storage.serializer import Serializer


class StoryThreadManager:
    """
    Manages ongoing narrative threads inside a creative project.

    Threads are persisted per project in:
        data/projects/<project_name>/story_threads.json
    """

    def __init__(self):
        self.threads = {}
        self.current_project = None
        self.storage = JSONStorage()

    def set_project(self, project_name):
        self.current_project = project_name
        self.threads = {}
        self._load()

    def _threads_file(self):
        if not self.current_project:
            return None

        return Paths.project(self.current_project) / "story_threads.json"

    def _load(self):
        path = self._threads_file()

        if path is None or not self.storage.exists(str(path)):
            return

        data = self.storage.load(str(path))

        if not isinstance(data, dict):
            return

        for name, thread_data in data.items():
            self.threads[name] = Serializer.deserialize(
                thread_data,
                StoryThread
            )

    def _save(self):
        path = self._threads_file()

        if path is None:
            return

        data = {
            name: Serializer.serialize(thread)
            for name, thread in self.threads.items()
        }

        self.storage.save(str(path), data)

    def create_thread(self, name, description=""):
        if name in self.threads:
            print(f"Story thread '{name}' already exists.")
            return self.threads[name]

        thread = StoryThread(
            name=name,
            description=description
        )

        self.threads[name] = thread
        self._save()

        return thread

    def save_thread(self, name=None, thread=None):
        if thread is not None:
            name = thread.name

        if not name:
            raise ValueError("Story thread name is required.")

        if name not in self.threads:
            raise ValueError(
                f"Story thread '{name}' does not exist."
            )

        if thread is not None:
            self.threads[name] = thread

        self._save()

        return self.threads[name]

    def get_thread(self, name):
        return self.threads.get(name)

    def list_threads(self):
        return list(self.threads.keys())

    def delete_thread(self, name):
        if name in self.threads:
            del self.threads[name]
            self._save()
