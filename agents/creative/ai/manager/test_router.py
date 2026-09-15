from ai.capabilities.capability import Capability

from ai.models.model import AIModel
from ai.models.registry import ModelRegistry

from ai.manager.router import AIRouter


registry = ModelRegistry()


models = [

    AIModel(
        name="DeepSeek",
        provider="OpenRouter",
        capabilities=[
            Capability.CREATIVE_WRITING
        ],
        context_window=128000,
        max_output_tokens=8192,
        supports_streaming=True,
        supports_tools=True,
        supports_json=True,
        is_local=False,
        priority=1
    ),

    AIModel(
        name="GPT OSS",
        provider="OpenRouter",
        capabilities=[
            Capability.CREATIVE_WRITING
        ],
        context_window=64000,
        max_output_tokens=8192,
        supports_streaming=True,
        supports_tools=True,
        supports_json=True,
        is_local=False,
        priority=3
    ),

    AIModel(
        name="Gemma",
        provider="OpenRouter",
        capabilities=[
            Capability.CREATIVE_WRITING
        ],
        context_window=32000,
        max_output_tokens=8192,
        supports_streaming=True,
        supports_tools=False,
        supports_json=False,
        is_local=False,
        priority=2
    )

]


for model in models:

    registry.register(model)


router = AIRouter(registry)


print()

print("Initial Ranked Models")

print()

for model in router.models_for(
    Capability.CREATIVE_WRITING
):

    print(model.name)


print()

print("Simulating DeepSeek Failures")

deepseek = registry.get("DeepSeek")


router.record_failure(deepseek)
router.record_failure(deepseek)
router.record_failure(deepseek)


print()

print("Models After DeepSeek Becomes Unhealthy")

print()

for model in router.models_for(
    Capability.CREATIVE_WRITING
):

    print(model.name)