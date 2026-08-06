from schemas.project import Project

from session.session import Session

from storage.project_repository import ProjectRepository
from storage.session_repository import SessionRepository


project_repo = ProjectRepository()
session_repo = SessionRepository()


project = Project(

    title="ELIRA Novel",

    genre="Fantasy"

)

project.summary = "Testing Storage Layer"

project.characters.append("John")

project.characters.append("Alice")

project.notes.append("First Storage Test")

project_repo.save(project)

loaded_project = project_repo.load(
    "ELIRA Novel"
)

print("\nLoaded Project\n")

print(loaded_project)


session = Session(

    session_id="demo-session",

    project="ELIRA Novel"

)

session.add_history(
    "Continue Chapter 5."
)

session.add_note(
    "Dark Fantasy Tone"
)

session_repo.save(session)

loaded_session = session_repo.load(
    "demo-session"
)

print("\nLoaded Session\n")

print(loaded_session)