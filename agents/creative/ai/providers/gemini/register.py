from ai.models.model import AIModel
from ai.models.registry import ModelRegistry

from ai.capabilities.capability import Capability


class GeminiRegistrar:
    """
    Registers Google Gemini models with ELIRA.
    """

    def register(
        self,
        registry: ModelRegistry
    ) -> int:

        model = AIModel(
            name="gemini-3.6-flash",
            provider="Gemini",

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
                Capability.TIMELINE_ANALYSIS,
                Capability.STORY_CONTINUITY,
                Capability.CHAPTER_SUMMARIZATION,
                Capability.STRUCTURAL_EDITING,
                Capability.DEVELOPMENTAL_EDITING,
                Capability.LINE_EDITING,
                Capability.PROOFREADING,
                Capability.STYLE_ANALYSIS,
                Capability.SUMMARIZATION,
                Capability.DOCUMENTATION,
                Capability.LONG_CONTEXT_REASONING,
                Capability.PLANNING,
                Capability.TASK_DECOMPOSITION,
            ],

            context_window=1000000,
            max_output_tokens=65536,

            supports_streaming=True,
            supports_tools=True,
            supports_json=True,

            is_local=False,
            priority=10,
            enabled=True
        )

        registry.register(model)

        return 1