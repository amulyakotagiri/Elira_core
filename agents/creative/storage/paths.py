from pathlib import Path


class Paths:
    """
    ELIRA storage locations.
    """

    ROOT = Path("data")

    PROJECTS = ROOT / "projects"

    SESSIONS = ROOT / "sessions"

    BACKUPS = ROOT / "backups"

    @staticmethod
    def project(project_name):

        return Paths.PROJECTS / project_name

    @staticmethod
    def project_file(project_name):

        return Paths.project(project_name) / "project.json"

    @staticmethod
    def session_file(session_id):

        return Paths.SESSIONS / f"{session_id}.json"