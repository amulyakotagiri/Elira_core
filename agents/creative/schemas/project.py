from dataclasses import dataclass, field
from typing import List


@dataclass
class Project:
    """
    Represents a creative project.
    """

    title: str
    genre: str
    summary: str = ""

    characters: List[str] = field(default_factory=list)
    chapters: List[str] = field(default_factory=list)
    locations: List[str] = field(default_factory=list)
    notes: List[str] = field(default_factory=list)

    status: str = "Planning"