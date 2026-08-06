from typing import Optional

from ai.capabilities.capability import Capability
from ai.models.model import AIModel
from ai.models.registry import ModelRegistry

from ai.selector.strategy import SelectionStrategy


class ModelSelector:
    """
    Selects the best model for a requested capability.
    """

    def __init__(self, registry: ModelRegistry):
        self.registry = registry

    def select(
        self,
        capability: Capability,
        strategy: SelectionStrategy = SelectionStrategy.PRIORITY,
    ) -> Optional[AIModel]:

        models = self.registry.models_for_capability(
            capability
        )

        if not models:
            return None

        if strategy == SelectionStrategy.PRIORITY:

            return sorted(
                models,
                key=lambda m: m.priority
            )[0]

        elif strategy == SelectionStrategy.LOCAL_FIRST:

            local = [
                model
                for model in models
                if model.is_local
            ]

            if local:

                return sorted(
                    local,
                    key=lambda m: m.priority
                )[0]

            return sorted(
                models,
                key=lambda m: m.priority
            )[0]

        elif strategy == SelectionStrategy.CLOUD_FIRST:

            cloud = [
                model
                for model in models
                if not model.is_local
            ]

            if cloud:

                return sorted(
                    cloud,
                    key=lambda m: m.priority
                )[0]

            return sorted(
                models,
                key=lambda m: m.priority
            )[0]

        elif strategy == SelectionStrategy.LARGEST_CONTEXT:

            return max(
                models,
                key=lambda m: m.context_window
            )

        return models[0]