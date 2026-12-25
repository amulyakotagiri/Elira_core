from dataclasses import dataclass


@dataclass
class TimelineEvent:
    """
    Represents a single story event.
    """

    chapter: int

    title: str

    description: str = ""

    location: str = ""

    characters: list[str] = None

    importance: str = "Normal"