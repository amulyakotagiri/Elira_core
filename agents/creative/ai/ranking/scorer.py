from ai.capabilities.capability import Capability
from ai.models.model import AIModel


class ModelScorer:
    """
    Scores models for a given capability.
    """

    def score(

        self,

        model: AIModel,

        capability: Capability

    ) -> int:

        score = 0

        # Supports requested capability
        if capability in model.capabilities:
            score += 50

        # Context window
        if model.context_window >= 128000:
            score += 20

        elif model.context_window >= 64000:
            score += 15

        elif model.context_window >= 32000:
            score += 10

        # Tool support
        if model.supports_tools:
            score += 10

        # JSON support
        if model.supports_json:
            score += 5

        # Streaming
        if model.supports_streaming:
            score += 5

        # Higher priority = lower number
        score += max(0, 20 - model.priority)

        return score