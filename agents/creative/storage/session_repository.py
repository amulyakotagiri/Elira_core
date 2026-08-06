from storage.json_storage import JSONStorage
from storage.serializer import Serializer
from storage.paths import Paths

from session.session import Session


class SessionRepository:
    """
    Saves and loads ELIRA sessions.
    """

    def __init__(self):

        self.storage = JSONStorage()

    def save(self, session: Session):

        path = Paths.session_file(
            session.session_id
        )

        data = Serializer.serialize(session)

        self.storage.save(
            str(path),
            data
        )

    def load(self, session_id: str):

        path = Paths.session_file(
            session_id
        )

        if not self.storage.exists(str(path)):

            return None

        data = self.storage.load(str(path))

        return Serializer.deserialize(
            data,
            Session
        )

    def exists(self, session_id: str):

        return self.storage.exists(
            str(Paths.session_file(session_id))
        )

    def delete(self, session_id: str):

        self.storage.delete(
            str(Paths.session_file(session_id))
        )