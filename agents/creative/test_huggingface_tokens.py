from ai.providers.huggingface.provider import HuggingFaceProvider


print()
print("================================")
print("HUGGING FACE TOKEN TEST")
print("================================")

provider = HuggingFaceProvider()

response = provider.generate(
    model="openai/gpt-oss-120b:fastest",
    prompt="Write one short sentence about a dark castle.",
    temperature=0.7,
    max_tokens=100
)

print()
print("Success:", response.success)
print("Provider:", response.provider)
print("Model:", response.model)
print("Content:", response.content)
print("Tokens Used:", response.tokens_used)
print("Prompt Tokens:", response.prompt_tokens)
print("Completion Tokens:", response.completion_tokens)
print("Finish Reason:", response.finish_reason)
print("Error:", response.error)
print("Metadata:", response.metadata)

print()
print("================================")
print("TEST COMPLETE")
print("================================")