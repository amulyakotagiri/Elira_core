from ai.models.registry import ModelRegistry

from ai.providers.openrouter.register import OpenRouterRegistrar


registry = ModelRegistry()

registrar = OpenRouterRegistrar()

count = registrar.register(

    registry

)

print()

print("Registered Models")

print(count)

print()

print("Registry\n")

for model in registry.list_models():

    print(model.name)