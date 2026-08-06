from ai.providers.openrouter.discovery import OpenRouterDiscovery
from ai.providers.openrouter.filters import OpenRouterFilters
from ai.providers.openrouter.provider import OpenRouterProvider


models = OpenRouterDiscovery().discover()

free_models = OpenRouterFilters.free_models(models)

print()

print("Available Free Models")

for i, model in enumerate(free_models):

    print(f"{i+1}. {model['id']}")

print()

selected = free_models[0]["id"]

print("Using Model")

print(selected)

provider = OpenRouterProvider()

response = provider.generate(

    model=selected,

    prompt="Write one short sentence introducing yourself."

)

print()

print(response)