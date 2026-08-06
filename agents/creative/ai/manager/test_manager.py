from ai.capabilities.capability import Capability

from ai.manager.ai_manager import AIManager
from ai.manager.request import AIRequest

from ai.models.model import AIModel
from ai.models.registry import ModelRegistry

from ai.providers.registry import ProviderRegistry
from ai.providers.mock_provider import MockProvider


# ------------------------
# Registry
# ------------------------

model_registry = ModelRegistry()

model_registry.register(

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

    )

)

provider_registry = ProviderRegistry()

provider_registry.register(

    MockProvider()

)

# ------------------------
# AI Manager
# ------------------------

manager = AIManager(

    model_registry,

    provider_registry

)

request = AIRequest(

    user_prompt="Continue Chapter 5.",

    capability=Capability.CREATIVE_WRITING

)

response = manager.generate(

    request

)

print(response)

print()

print("Calling Again (Should Use Cache)")

response = manager.generate(

    request

)

print(response)