from ai.capabilities.capability import Capability

from ai.models.model import AIModel
from ai.models.registry import ModelRegistry

from ai.providers.registry import ProviderRegistry
from ai.providers.mock_provider import MockProvider

from ai.inference.inference_engine import InferenceEngine


# ------------------------
# Model Registry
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

# ------------------------
# Provider Registry
# ------------------------

provider_registry = ProviderRegistry()

provider_registry.register(

    MockProvider()

)

# ------------------------
# Inference Engine
# ------------------------

engine = InferenceEngine(

    provider_registry

)

model = model_registry.get(

    "DeepSeek-V3"

)

response = engine.generate(

    model=model,

    prompt="Continue Chapter 5."

)

print(response)