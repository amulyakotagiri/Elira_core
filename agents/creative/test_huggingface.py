from ai.providers.huggingface.config import load_config
from ai.providers.huggingface.client import HuggingFaceClient


print("=" * 60)
print("ELIRA HUGGING FACE TEST")
print("=" * 60)

try:
    config = load_config()

    print()
    print("API key loaded: YES")
    print("Testing model: openai/gpt-oss-120b:fastest")

    client = HuggingFaceClient()

    result = client.chat(
        model="openai/gpt-oss-120b:fastest",
        prompt=(
            "Rewrite this sentence in clear, natural prose. "
            "Return only the rewritten sentence:\n\n"
            "The corridor began to wind and twist, "
            "leading us deeper into the bowels of Aetheria."
        ),
        temperature=0.1,
        max_tokens=150
    )

    print()
    print("MODEL:")
    print(result.get("model"))

    print()
    print("RESPONSE:")
    print(result.get("text"))

    print()
    print("FINISH REASON:")
    print(result.get("finish_reason"))

    print()
    print("LATENCY:")
    print(f"{result.get('latency', 0):.2f}s")

    print()
    print("=" * 60)
    print("HUGGING FACE TEST COMPLETE")
    print("=" * 60)

except Exception as error:

    print()
    print("=" * 60)
    print("HUGGING FACE TEST FAILED")
    print("=" * 60)

    print()
    print("ERROR:")
    print(error)