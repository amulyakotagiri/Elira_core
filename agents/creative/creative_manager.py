from schemas.project import Project
from storage.project_repository import ProjectRepository
from storage.paths import Paths


class CreativeManager:

    def __init__(self):
        self.projects = {}
        self.repository = ProjectRepository()
        self._load_projects()

    def _load_projects(self):
        """
        Discover persisted projects using the existing Paths.project_file()
        convention.
        """
        projects_root = Paths.project_file("").parent

        if not projects_root.exists():
            return

        for project_dir in projects_root.iterdir():
            if not project_dir.is_dir():
                continue

            project_file = project_dir / "project.json"

            if not project_file.exists():
                continue

            try:
                project = self.repository.load(project_dir.name)

                if project is not None:
                    self.projects[project.title] = project

            except Exception:
                continue

    def create_project(self, title, genre):
        if title in self.projects:
            return self.projects[title]

        existing = self.repository.load(title)

        if existing is not None:
            self.projects[title] = existing
            return existing

        project = Project(
            title=title,
            genre=genre
        )

        self.projects[title] = project
        self.repository.save(project)

        return project

    def get_project(self, title):
        if title in self.projects:
            return self.projects[title]

        project = self.repository.load(title)

        if project is not None:
            self.projects[title] = project

        return project

    def save_project(self, project):
        if project is None:
            return None

        self.projects[project.title] = project
        self.repository.save(project)

        return project

    def delete_project(self, title):
        self.projects.pop(title, None)
        self.repository.delete(title)

    def list_projects(self):
        return list(self.projects.keys())
