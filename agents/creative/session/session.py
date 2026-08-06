from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional


@dataclass
class Session:
    """
    Represents one active ELIRA writing session.
    """

    session_id: str

    project: str

    chapter: int = 0

    user: str = "Creator"

    started_at: datetime = field(default_factory=datetime.now)

    last_activity: datetime = field(default_factory=datetime.now)

    active_model: Optional[str] = None

    active_provider: Optional[str] = None

    active_capability: Optional[str] = None

    history: List[str] = field(default_factory=list)

    notes: List[str] = field(default_factory=list)

    metadata: dict = field(default_factory=dict)

    is_active: bool = True

    def touch(self):
        """
        Updates the last activity timestamp.
        """
        self.last_activity = datetime.now()

    def add_history(self, message: str):
        """
        Adds a message to the session history.
        """
        self.history.append(message)
        self.touch()

    def add_note(self, note: str):
        """
        Adds a session note.
        """
        self.notes.append(note)
        self.touch()