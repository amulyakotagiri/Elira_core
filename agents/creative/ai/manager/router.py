from typing import List

from ai.capabilities.capability import Capability
from ai.models.model import AIModel
from ai.models.registry import ModelRegistry


class AIRouter:
    """
    Routes capabilities to the best candidate models.

    The router never hardcodes model objects.
    It queries the ModelRegistry and returns
    AIModel instances sorted by priority.
    """

    def __init__(self, registry: ModelRegistry):

        self.registry = registry

    def models_for(
        self,
        capability: Capability
    ) -> List[AIModel]:

        models = self.registry.models_for_capability(
            capability
        )

        models.sort(
            key=lambda m: m.priority
        )

        return models