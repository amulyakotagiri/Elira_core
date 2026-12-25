from ai.capabilities.capability import Capability
from ai.manager.cache import ResponseCache
from ai.manager.request import AIRequest
from ai.response import AIResponse


cache = ResponseCache()

request = AIRequest(

    user_prompt="Continue Chapter 5.",

    capability=Capability.CREATIVE_WRITING

)

response = AIResponse(

    success=True,

    content="John opened the ancient gate.",

    model="DeepSeek-V3",

    provider="OpenRouter",

    tokens_used=245

)

key = cache.build_key(

    request,

    "DeepSeek-V3"

)

cache.put(

    key,

    response

)

print()

print("Cache Size")

print(cache.size())

print()

print("Cached Response")

print(cache.get(key))

print()

print("Missing Key")

print(cache.get("unknown"))