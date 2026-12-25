from ai.providers.openrouter.client import OpenRouterClient


client = OpenRouterClient()

models = client.get_models()

print()

print("Keys")

print(models.keys())

print()

print("Number of Models")

print(len(models["data"]))