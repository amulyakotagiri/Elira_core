from ai.models.model import AIModel
from ai.models.registry import ModelRegistry

from ai.capabilities.capability import Capability


class DeepSeekRegistrar:

    def register(
        self,
        registry: ModelRegistry
    ) -> int:

        model = AIModel(
            name="deepseek-chat",
            provider="DeepSeek",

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

            context_window=65536,
            max_output_tokens=8192,

            supports_streaming=True,
            supports_tools=True,
            supports_json=True,

            is_local=False,
            priority=55,
            enabled=True
        )

        registry.register(model)

        return 1