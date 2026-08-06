from ai.capabilities.capability import Capability
from ai.models.model import AIModel


class OpenRouterMapper:
    """
    Converts OpenRouter JSON into AIModel objects.
    """

    DEFAULT_CAPABILITIES = [

        Capability.CREATIVE_WRITING,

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

            capabilities=OpenRouterMapper.DEFAULT_CAPABILITIES,

            context_window=context,

            max_output_tokens=8192,

            supports_streaming=True,

            supports_tools=False,

            supports_json=False,

            is_local=False,

            priority=999

        )