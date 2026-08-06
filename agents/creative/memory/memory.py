from dataclasses import dataclass, field
from datetime import datetime
from typing import Any


@dataclass
class Memory:

    """
    Represents one memory item.
    """

    category: str

    title: str

    content: str

    source: str = ""

    importance: int = 5

    tags: list[str] = field(default_factory=list)

    metadata: dict[str, Any] = field(default_factory=dict)

    created_at: datetime = field(default_factory=datetime.now)

    accessed_at: datetime = field(default_factory=datetime.now)

    access_count: int = 0

    def access(self):

        self.access_count += 1

        self.accessed_at = datetime.now()