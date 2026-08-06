from ai.providers.openrouter.discovery import OpenRouterDiscovery
from ai.providers.openrouter.filters import OpenRouterFilters


discovery = OpenRouterDiscovery()

models = discovery.discover()

free_models = OpenRouterFilters.free_models(models)

print()

print("Total Models")

print(len(models))

print()

print("Free Models")

print(len(free_models))

print()

print("First 10 Free Models\n")

for model in free_models[:10]:

    print(model["id"])