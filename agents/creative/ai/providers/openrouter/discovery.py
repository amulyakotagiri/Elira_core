from ai.providers.openrouter.client import OpenRouterClient


class OpenRouterDiscovery:
    """
    Downloads available models from OpenRouter.
    """

    def __init__(self):

        self.client = OpenRouterClient()

    def discover(self):

        response = self.client.get_models()

        return response["data"]