from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class CreativeState:
    """
    Stores the current state of the Creative Director.
    """

    current_project: Optional[str] = None
    current_chapter: int = 0
    writing_style: str = "Default"

    active_characters: List[str] = field(default_factory=list)
    active_locations: List[str] = field(default_factory=list)

    progress: float = 0.0