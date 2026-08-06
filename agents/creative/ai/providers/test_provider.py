from ai.providers.registry import ProviderRegistry
from ai.providers.mock_provider import MockProvider

registry = ProviderRegistry()

mock = MockProvider()

registry.register(mock)

print("Registered Providers:\n")

for provider in registry.list():
    print(provider.name)

print("\nGenerating Response...\n")

response = mock.generate(
    model="DeepSeek-V3",
    prompt="Continue Chapter 5."
)

print(response)