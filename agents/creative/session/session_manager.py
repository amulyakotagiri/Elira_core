import uuid

from session.session import Session


class SessionManager:
    """
    Manages active ELIRA sessions.
    """

    def __init__(self):

        self.sessions = {}

        self.active_session = None

    def create_session(
        self,
        project: str,
        chapter: int = 0,
        user: str = "Creator"
    ):

        session = Session(

            session_id=str(uuid.uuid4()),

            project=project,

            chapter=chapter,

            user=user

        )

        self.sessions[session.session_id] = session

        self.active_session = session

        return session

    def get_session(self, session_id):

        return self.sessions.get(session_id)

    def get_active_session(self):

        return self.active_session

    def set_active_session(self, session_id):

        session = self.get_session(session_id)

        if session:

            self.active_session = session

        return session

    def close_session(self, session_id):

        session = self.get_session(session_id)

        if session:

            session.is_active = False

            if self.active_session == session:

                self.active_session = None

    def list_sessions(self):

        return list(self.sessions.values())