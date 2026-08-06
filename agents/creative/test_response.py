from ai.response import AIResponse


response = AIResponse(
    success=True,
    content="Hello from ELIRA!",
    model="DeepSeek-V3",
    provider="DeepSeek",
    tokens_used=245
)

print(response)