from ai.capabilities.capability import Capability

from ai.models.model import AIModel
from ai.models.registry import ModelRegistry

from ai.selector.model_selector import ModelSelector
from ai.selector.strategy import SelectionStrategy


registry = ModelRegistry()

registry.register(

    AIModel(

        name="DeepSeek-V3",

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

    )

)

registry.register(

    AIModel(

        name="Qwen3-8B",

        provider="Ollama",

        capabilities=[
            Capability.CREATIVE_WRITING
        ],

        context_window=32000,

        max_output_tokens=4096,

        supports_streaming=True,

        supports_tools=False,

        supports_json=True,

        is_local=True,

        priority=2

    )

)

selector = ModelSelector(registry)

print("Priority Strategy")

print(
    selector.select(
        Capability.CREATIVE_WRITING,
        SelectionStrategy.PRIORITY
    )
)

print()

print("Local First")

print(
    selector.select(
        Capability.CREATIVE_WRITING,
        SelectionStrategy.LOCAL_FIRST
    )
)

print()

print("Largest Context")

print(
    selector.select(
        Capability.CREATIVE_WRITING,
        SelectionStrategy.LARGEST_CONTEXT
    )
)