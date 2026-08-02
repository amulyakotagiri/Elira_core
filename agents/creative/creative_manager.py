from schemas.project import Project


class CreativeManager:
    """
    Manages all creative projects.
    """

    def __init__(self):
        self.projects = {}

    def create_project(self, title, genre):
        project = Project(title=title, genre=genre)
        self.projects[title] = project
        return project

    def get_project(self, title):
        return self.projects.get(title)

    def list_projects(self):
        return list(self.projects.keys())