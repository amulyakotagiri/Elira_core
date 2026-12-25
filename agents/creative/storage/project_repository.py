from storage.json_storage import JSONStorage
from storage.serializer import Serializer
from storage.paths import Paths

from schemas.project import Project


class ProjectRepository:
    """
    Saves and loads ELIRA projects.
    """

    def __init__(self):

        self.storage = JSONStorage()

    def save(self, project: Project):

        path = Paths.project_file(project.title)

        data = Serializer.serialize(project)

        self.storage.save(
            str(path),
            data
        )

    def load(self, title: str):

        path = Paths.project_file(title)

        if not self.storage.exists(str(path)):
            return None

        data = self.storage.load(str(path))

        return Serializer.deserialize(
            data,
            Project
        )

    def exists(self, title: str):

        return self.storage.exists(
            str(Paths.project_file(title))
        )

    def delete(self, title: str):

        self.storage.delete(
            str(Paths.project_file(title))
        )