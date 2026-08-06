from dataclasses import dataclass, field
from typing import Any, Optional

from ai.capabilities.capability import Capability


@dataclass
class AIRequest:
    """
    Standard AI request used throughout ELIRA.
    """

    # Required
    user_prompt: str
    capability: Capability

    # Optional prompts
    system_prompt: str = ""

    # Generation settings
    temperature: float = 0.7
    max_tokens: int = 4096
    top_p: float = 1.0

    # Response options
    stream: bool = False
    json_mode: bool = False

    # Preferred model/provider (optional)
    preferred_model: Optional[str] = None
    preferred_provider: Optional[str] = None

    # Extra metadata
    metadata: dict[str, Any] = field(default_factory=dict)