from ai.models.model import AIModel
from ai.models.registry import ModelRegistry

from ai.capabilities.capability import Capability


class OllamaRegistrar:
    """
    Registers local Ollama models with ELIRA.
    """

    def register(
        self,
        registry: ModelRegistry
    ) -> int:

        model = AIModel(
            name="qwen3:8b",

            provider="Ollama",

            capabilities=[
                Capability.CREATIVE_WRITING,
                Capability.BRAINSTORMING,
                Capability.STORY_CONTINUATION,
                Capability.STORY_PLANNING,
                Capability.DIALOGUE_GENERATION,
                Capability.SCENE_GENERATION,
                Capability.CHARACTER_CREATION,
                Capability.CHARACTER_ANALYSIS,
                Capability.WORLD_BUILDING,
                Capability.SUMMARIZATION,
                Capability.RESEARCH,
                Capability.DOCUMENTATION,
                Capability.LINE_EDITING,
                Capability.STRUCTURAL_EDITING
            ],

            context_window=32768,

            max_output_tokens=8192,

            supports_streaming=True,

            supports_tools=False,

            supports_json=False,

            is_local=True,

            priority=40,

            enabled=True
        )

        registry.register(model)

        return 1