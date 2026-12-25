from ai.providers.openrouter.discovery import OpenRouterDiscovery
from ai.providers.openrouter.filters import OpenRouterFilters
from ai.providers.openrouter.mapper import OpenRouterMapper


models = OpenRouterDiscovery().discover()

free_models = OpenRouterFilters.free_models(

    models

)

mapped = [

    OpenRouterMapper.to_model(m)

    for m in free_models

]

print()

print("Mapped Models\n")

for model in mapped[:5]:

    print(model)
