from dataclasses import dataclass, field
from typing import List, Dict


@dataclass
class ProjectBible:
    """
    Central creative reference for a project.

    The Project Bible stores the high-level creative facts,
    rules, themes, and references that should remain consistent
    across the entire project.
    """

    project: str = ""
    premise: str = ""
    genre: str = ""

    themes: List[str] = field(default_factory=list)
    tone: List[str] = field(default_factory=list)

    characters: List[str] = field(default_factory=list)
    locations: List[str] = field(default_factory=list)
    timeline_events: List[str] = field(default_factory=list)
    story_threads: List[str] = field(default_factory=list)

    world_rules: List[str] = field(default_factory=list)
    continuity_rules: List[str] = field(default_factory=list)
    style_rules: List[str] = field(default_factory=list)

    key_facts: List[str] = field(default_factory=list)
    notes: List[str] = field(default_factory=list)

    metadata: Dict[str, str] = field(default_factory=dict)
