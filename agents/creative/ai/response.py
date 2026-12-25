from dataclasses import dataclass, field
from typing import Any, Dict, Optional


@dataclass
class AIResponse:
    """
    Standard response returned by every AI provider.
    """

    success: bool

    content: str

    model: str

    provider: str

    # Total tokens used by the request.
    tokens_used: int = 0

    # Prompt/input tokens.
    prompt_tokens: int = 0

    # Generated/output tokens.
    completion_tokens: int = 0

    # Why the model stopped generating.
    finish_reason: Optional[str] = None

    # Error message if the request failed.
    error: Optional[str] = None

    # Additional provider-specific information.
    metadata: Dict[str, Any] = field(
        default_factory=dict
    )