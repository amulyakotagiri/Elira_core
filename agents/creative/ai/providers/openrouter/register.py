from ai.models.registry import ModelRegistry

from ai.providers.openrouter.discovery import OpenRouterDiscovery
from ai.providers.openrouter.filters import OpenRouterFilters
from ai.providers.openrouter.mapper import OpenRouterMapper


class OpenRouterRegistrar:
    """
    Discovers, filters and registers
    available OpenRouter free models.
    """

    def __init__(self):
        self.discovery = OpenRouterDiscovery()

    def register(
        self,
        registry: ModelRegistry
    ):

        models = self.discovery.discover()

        free = OpenRouterFilters.free_models(
            models
        )

        count = 0

        # Register ALL available free models.
        # Do not limit this to only the first 2.
        for model in free:

            try:

                mapped_model = OpenRouterMapper.to_model(
                    model
                )

                registry.register(
                    mapped_model
                )

                count += 1

            except Exception as error:

                print(
                    f"âš  Could not register model: {error}"
                )

        return count