from ai.models.model import AIModel
from ai.models.registry import ModelRegistry
from ai.capabilities.capability import Capability

registry = ModelRegistry()

registry.register(

    AIModel(
        name="DeepSeek-V3",
        provider="DeepSeek",
        capabilities=[
            Capability.CREATIVE_WRITING,
            Capability.STRUCTURAL_EDITING,
            Capability.STORY_CONTINUATION
        ],
        context_window=128000,
        max_output_tokens=8192,
        supports_streaming=True,
        supports_tools=True,
        supports_json=True,
        is_local=False,
        priority=1
    )
)

registry.register(

    AIModel(
        name="Qwen3-8B",
        provider="Ollama",
        capabilities=[
            Capability.CREATIVE_WRITING,
            Capability.BRAINSTORMING
        ],
        context_window=32768,
        max_output_tokens=4096,
        supports_streaming=True,
        supports_tools=False,
        supports_json=True,
        is_local=True,
        priority=2
    )
)

print("All Models\n")

for model in registry.list_models():
    print(model.name)

print("\nCreative Writing Models\n")

for model in registry.models_for_capability(
    Capability.CREATIVE_WRITING
):
    print(model.name)

print("\nLocal Models\n")

for model in registry.local_models():
    print(model.name)

print("\nCloud Models\n")

for model in registry.cloud_models():
    print(model.name)