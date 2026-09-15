from ai.capabilities.capability import Capability
from ai.models.model import AIModel


class OpenRouterMapper:
    """
    Converts OpenRouter JSON into AIModel objects.
    """

    DEFAULT_CAPABILITIES = [

        # Creative writing
        Capability.CREATIVE_WRITING,
        Capability.STORY_CONTINUATION,
        Capability.STORY_PLANNING,
        Capability.DIALOGUE_GENERATION,
        Capability.SCENE_GENERATION,
        Capability.CHARACTER_CREATION,
        Capability.CHARACTER_ANALYSIS,
        Capability.WORLD_BUILDING,

        # Story analysis
        Capability.TIMELINE_ANALYSIS,
        Capability.STORY_CONTINUITY,
        Capability.CHAPTER_SUMMARIZATION,

        # Editing
        Capability.STRUCTURAL_EDITING,
        Capability.DEVELOPMENTAL_EDITING,
        Capability.LINE_EDITING,
        Capability.PROOFREADING,
        Capability.STYLE_ANALYSIS,

        # General
        Capability.BRAINSTORMING,
        Capability.SUMMARIZATION,
        Capability.RESEARCH,
        Capability.DOCUMENTATION
    ]

    @staticmethod
    def to_model(data):

        context = data.get(
            "context_length",
            8192
        )

        return AIModel(

            name=data["id"],

            provider="OpenRouter",

            capabilities=list(
                OpenRouterMapper.DEFAULT_CAPABILITIES
            ),

            context_window=context,

            max_output_tokens=8192,

            supports_streaming=True,

            supports_tools=False,

            supports_json=False,

            is_local=False,

            priority=999
        )