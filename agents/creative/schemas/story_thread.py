from dataclasses import dataclass, field
from typing import List


@dataclass
class StoryThread:
    """
    Represents an ongoing narrative thread or story arc.
    """

    name: str

    description: str = ""

    status: str = "Open"

    importance: str = "Normal"

    chapters: List[int] = field(default_factory=list)

    characters: List[str] = field(default_factory=list)

    locations: List[str] = field(default_factory=list)

    developments: List[str] = field(default_factory=list)

    resolution: str = ""

    notes: List[str] = field(default_factory=list)
