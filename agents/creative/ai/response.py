from dataclasses import dataclass
from typing import Optional


@dataclass
class AIResponse:
    """
    Standard response returned by every AI provider.
    """

    success: bool

    content: str

    model: str

    provider: str

    tokens_used: int = 0

    finish_reason: Optional[str] = None

    error: Optional[str] = None