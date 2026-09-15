from groq import Groq

from ai.providers.groq.config import load_config


print()
print("=" * 50)
print("ELIRA GROQ GPT-OSS 120B TEST")
print("=" * 50)
print()

config = load_config()

print("API key loaded: YES")
print("Testing model: openai/gpt-oss-120b")
print()

client = Groq(
    api_key=config.api_key
)

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "system",
            "content": (
                "You are ELIRA's writing assistant. "
                "Return only the requested text."
            )
        },
        {
            "role": "user",
            "content": (
                "Rewrite this sentence in clear literary prose. "
                "Preserve the meaning and return only the revised sentence:\n\n"
                "The corridor began to wind and twist, leading us "
                "deeper into the bowels of Aetheria."
            )
        }
    ],
    temperature=0.1,
    max_tokens=150
)

print("MODEL:")
print(response.model)

print()
print("RESPONSE:")
print(response.choices[0].message.content)

print()
print("FINISH REASON:")
print(response.choices[0].finish_reason)

print()
print("=" * 50)
print("GROQ TEST COMPLETE")
print("=" * 50)