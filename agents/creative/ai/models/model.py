from dataclasses import dataclass, field
from typing import List

from ai.capabilities.capability import Capability


@dataclass
class AIModel:
    """
    Describes an AI model and its capabilities.
    """

    name: str

    provider: str

    capabilities: List[Capability] = field(default_factory=list)

    context_window: int = 0

    max_output_tokens: int = 0

    supports_streaming: bool = False

    supports_tools: bool = False

    supports_json: bool = False

    is_local: bool = False

    priority: int = 100

    enabled: bool = True