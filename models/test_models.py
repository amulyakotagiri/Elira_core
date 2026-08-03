from models.model_registry import ModelRegistry
from models.model_availability import ModelAvailability

from models.qwen_coder import qwen_coder
from models.deepseek import deepseek
from models.glm import glm


registry = ModelRegistry()

registry.register(qwen_coder)
registry.register(deepseek)
registry.register(glm)


print("Registered models:")
print(registry.info())


availability = ModelAvailability()

print("\nModel availability:")

for model in registry.list_models():
    available = availability.is_available(model)

    print(
        f"{model.name}: "
        f"{'AVAILABLE' if available else 'NOT AVAILABLE'}"
    )