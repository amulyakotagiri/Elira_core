from dataclasses import dataclass, field
from typing import List


@dataclass
class Character:
    """
    Represents a story character.
    """

    name: str
    age: int = 0
    gender: str = ""

    appearance: str = ""
    personality: str = ""

    goals: List[str] = field(default_factory=list)
    fears: List[str] = field(default_factory=list)
    strengths: List[str] = field(default_factory=list)
    weaknesses: List[str] = field(default_factory=list)

    relationships: List[str] = field(default_factory=list)

    speech_style: str = ""

    current_location: str = ""

    status: str = "Alive"

    notes: List[str] = field(default_factory=list)