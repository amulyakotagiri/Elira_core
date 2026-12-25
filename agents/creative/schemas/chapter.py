from dataclasses import dataclass, field
from typing import List


@dataclass
class Chapter:
    """
    Represents a single chapter in a project.
    """

    number: int
    title: str

    summary: str = ""

    characters: List[str] = field(default_factory=list)

    locations: List[str] = field(default_factory=list)

    events: List[str] = field(default_factory=list)

    word_count: int = 0

    status: str = "Draft"

    draft: str = ""

    revision_notes: List[str] = field(default_factory=list)