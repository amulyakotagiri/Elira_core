from ai.models.model import AIModel
from ai.capabilities.capability import Capability


model = AIModel(
    name="DeepSeek-V3",
    provider="DeepSeek",
    capabilities=[
        Capability.CREATIVE_WRITING,
        Capability.STORY_CONTINUATION,
        Capability.STRUCTURAL_EDITING
    ],
    context_window=128000,
    max_output_tokens=8192,
    supports_streaming=True,
    supports_tools=True,
    supports_json=True,
    is_local=False,
    priority=1
)

print(model)