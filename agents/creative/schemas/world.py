from dataclasses import dataclass, field
from typing import List


@dataclass
class World:
    """
    Represents an entire fictional world.
    """

    name: str

    description: str = ""

    continents: List[str] = field(default_factory=list)

    kingdoms: List[str] = field(default_factory=list)

    cities: List[str] = field(default_factory=list)

    villages: List[str] = field(default_factory=list)

    religions: List[str] = field(default_factory=list)

    cultures: List[str] = field(default_factory=list)

    languages: List[str] = field(default_factory=list)

    magic_systems: List[str] = field(default_factory=list)

    technologies: List[str] = field(default_factory=list)

    history: List[str] = field(default_factory=list)

    notes: List[str] = field(default_factory=list)