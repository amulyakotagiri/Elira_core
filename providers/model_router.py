from providers.base_provider import BaseProvider


class ModelRouter:
    """Routes requests to language models."""

    def __init__(self):
        self.providers = {}

    def register(self, capability: str, provider: BaseProvider):
        self.providers[capability] = provider

    def generate(self, capability: str, prompt: str):

        provider = self.providers.get(capability)

        if provider is None:
            raise RuntimeError(
                f"No provider registered for '{capability}'."
            )

        return provider.generate(prompt)