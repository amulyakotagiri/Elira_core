from ai.providers.gemini.provider import GeminiProvider


print()
print("================================")
print("TESTING GEMINI")
print("================================")


provider = GeminiProvider()


response = provider.generate(
    model="gemini-3.6-flash",
    prompt="Write one short sentence about a dark fantasy kingdom.",
    temperature=0.7,
    max_tokens=100
)


print()
print("Success:", response.success)
print("Provider:", response.provider)
print("Model:", response.model)
print("Content:", response.content)
print("Error:", response.error)
print("Metadata:", response.metadata)