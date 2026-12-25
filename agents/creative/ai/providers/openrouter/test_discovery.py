from ai.providers.openrouter.discovery import OpenRouterDiscovery


discovery = OpenRouterDiscovery()

models = discovery.discover()

print()

print("Total Models")

print(len(models))

print()

print("First Five Models\n")

for model in models[:5]:

    print(model["id"])