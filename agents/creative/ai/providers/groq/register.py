from ai.models.registry import ModelRegistry
from ai.models.model import AIModel

from ai.capabilities.capability import Capability


class GroqRegistrar:

    def register(
        self,
        registry: ModelRegistry
    ):

        model = AIModel(
            name="openai/gpt-oss-120b",

            provider="Groq",

            capabilities=[
                Capability.CREATIVE_WRITING,
                Capability.BRAINSTORMING,
                Capability.STORY_CONTINUATION,
                Capability.SUMMARIZATION,
                Capability.RESEARCH,
                Capability.DOCUMENTATION,
                Capability.LINE_EDITING,
                Capability.STRUCTURAL_EDITING
            ],

            context_window=131072,

            max_output_tokens=65536,

            supports_streaming=True,

            supports_tools=True,

            supports_json=True,

            is_local=False,

            # High priority, but NOT the only model.
            priority=100,

            enabled=True
        )

        registry.register(model)

        return 1