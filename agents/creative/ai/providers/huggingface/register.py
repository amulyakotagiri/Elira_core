from ai.models.model import AIModel
from ai.models.registry import ModelRegistry

from ai.capabilities.capability import Capability


class HuggingFaceRegistrar:
    """
    Registers Hugging Face models with ELIRA.
    """

    def register(
        self,
        registry: ModelRegistry
    ) -> int:

        model = AIModel(
            name="openai/gpt-oss-120b:fastest",
            provider="HuggingFace",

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

                # Editing capabilities
                Capability.LINE_EDITING,
                Capability.STRUCTURAL_EDITING
            ],

            context_window=131072,
            max_output_tokens=16384,

            supports_streaming=True,
            supports_tools=False,
            supports_json=False,

            is_local=False,
            priority=60,
            enabled=True
        )

        registry.register(model)

        return 1