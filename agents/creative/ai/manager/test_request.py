from ai.capabilities.capability import Capability
from ai.manager.request import AIRequest


request = AIRequest(

    user_prompt="Continue Chapter 5.",

    capability=Capability.CREATIVE_WRITING,

    system_prompt="You are ELIRA.",

    temperature=0.8,

    max_tokens=3000,

    preferred_model="DeepSeek-V3"

)

print(request)