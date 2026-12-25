from ai.capabilities.capability import Capability

from ai.manager.fallback import FallbackManager
from ai.manager.health_monitor import ModelHealth

from ai.models.model import AIModel

from ai.response import AIResponse


health = {}


manager = FallbackManager(
    health
)


models = [

    AIModel(
        name="DeepSeek-V3",
        provider="Mock",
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
        name="Qwen3-8B",
        provider="Mock",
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
    ),

    AIModel(
        name="Llama-3.3",
        provider="Mock",
        capabilities=[
            Capability.CREATIVE_WRITING
        ],
        context_window=128000,
        max_output_tokens=8192,
        supports_streaming=True,
        supports_tools=True,
        supports_json=True,
        is_local=False,
        priority=3
    )

]


def fake_generate(model):

    print(f"Trying {model.name}")

    if model.name == "DeepSeek-V3":

        return AIResponse(
            success=False,
            content="",
            model=model.name,
            provider=model.provider,
            error="429 Rate Limit"
        )

    if model.name == "Qwen3-8B":

        return AIResponse(
            success=False,
            content="",
            model=model.name,
            provider=model.provider,
            error="Timeout"
        )

    return AIResponse(
        success=True,
        content="Generated using Llama-3.3",
        model=model.name,
        provider=model.provider
    )


result = manager.execute(
    models,
    fake_generate
)


print()

print("Final Result")

print(result)

print()

print("Shared Health")

for name, status in health.items():

    print(
        name,
        "Failures:",
        status.failed_requests,
        "Healthy:",
        status.healthy
    )