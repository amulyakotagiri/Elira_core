from ai.models.registry import ModelRegistry

from ai.providers.openrouter.discovery import OpenRouterDiscovery
from ai.providers.openrouter.filters import OpenRouterFilters
from ai.providers.openrouter.mapper import OpenRouterMapper


class OpenRouterRegistrar:
    """
    Discovers, filters and registers
    OpenRouter models.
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

        for model in free:

            registry.register(

                OpenRouterMapper.to_model(

                    model

                )

            )

            count += 1

        return count