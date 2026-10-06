from dataclasses import dataclass, field
from typing import List


@dataclass
class ProjectContext:
    """
    Complete context sent to the AI.
    """

    project: str = ""

    chapter: int = 0

    summary: str = ""

    # Existing chapter text
    chapter_content: str = ""

    # Keep this for compatibility with older code
    existing_content: str = ""

    genre: str = ""

    characters: List[str] = field(
        default_factory=list
    )

    locations: List[str] = field(
        default_factory=list
    )

    timeline: List[str] = field(
        default_factory=list
    )

    world: str = ""

    style: dict = field(
        default_factory=dict
    )

    notes: List[str] = field(
        default_factory=list
    )

    memories: List[str] = field(
        default_factory=list
    )

    unresolved_threads: List[str] = field(
        default_factory=list
    )

    chapter_events: List[str] = field(
        default_factory=list
    )
