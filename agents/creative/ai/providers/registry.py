from typing import Dict, Optional

from ai.providers.provider import AIProvider


class ProviderRegistry:
    """
    Stores all AI providers.
    """

    def __init__(self):
        self.providers: Dict[str, AIProvider] = {}

    def register(self, provider: AIProvider):

        self.providers[provider.name] = provider

    def get(self, name: str) -> Optional[AIProvider]:

        return self.providers.get(name)

    def list(self):

        return list(self.providers.values())