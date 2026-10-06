import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from schemas.project_bible import ProjectBible
from storage.json_storage import JSONStorage
from storage.paths import Paths
from storage.serializer import Serializer


class ProjectBibleManager:
    """
    Persistent manager for the Project Bible.

    Each project gets its own project_bible.json file.
    """

    def __init__(self):
        self.bibles = {}
        self.current_project = None
        self.storage = JSONStorage()

    def set_project(self, project_name):
        self.current_project = project_name
        self.bibles = {}
        self._load()

    def _bible_file(self):
        if not self.current_project:
            return None

        return Paths.project(self.current_project) / "project_bible.json"

    def _load(self):
        path = self._bible_file()

        if path is None:
            return

        if not self.storage.exists(str(path)):
            return

        data = self.storage.load(str(path))

        if not isinstance(data, dict):
            return

        for project_name, bible_data in data.items():
            self.bibles[project_name] = Serializer.deserialize(
                bible_data,
                ProjectBible
            )

    def _save(self):
        path = self._bible_file()

        if path is None:
            return

        data = {
            project_name: Serializer.serialize(bible)
            for project_name, bible in self.bibles.items()
        }

        self.storage.save(str(path), data)

    def create_bible(self, project_name=None, premise="", genre=""):
        project_name = project_name or self.current_project

        if not project_name:
            raise ValueError("Project name is required.")

        if project_name in self.bibles:
            return self.bibles[project_name]

        bible = ProjectBible(
            project=project_name,
            premise=premise,
            genre=genre
        )

        self.bibles[project_name] = bible
        self._save()

        return bible

    def save_bible(self, project_name=None, bible=None):
        project_name = project_name or self.current_project

        if bible is not None:
            project_name = bible.project

        if not project_name:
            raise ValueError("Project name is required.")

        if bible is None:
            bible = self.bibles.get(project_name)

        if bible is None:
            raise ValueError(
                f"Project Bible for '{project_name}' does not exist."
            )

        self.bibles[project_name] = bible
        self._save()

        return bible

    def get_bible(self, project_name=None):
        project_name = project_name or self.current_project

        if not project_name:
            return None

        return self.bibles.get(project_name)

    def list_bibles(self):
        return list(self.bibles.keys())

    def delete_bible(self, project_name=None):
        project_name = project_name or self.current_project

        if project_name in self.bibles:
            del self.bibles[project_name]
            self._save()
