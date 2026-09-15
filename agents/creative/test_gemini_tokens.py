from ai.providers.gemini.client import GeminiClient


class MockUsage:
    prompt_token_count = 46
    candidates_token_count = 154
    total_token_count = 200


class MockPart:
    text = "Test Gemini response."


class MockContent:
    parts = [MockPart()]


class MockCandidate:
    content = MockContent()
    finish_reason = "STOP"


class MockResponse:
    candidates = [MockCandidate()]
    usage_metadata = MockUsage()


# Create client without making an API request
client = object.__new__(GeminiClient)

# Directly test the extraction logic
response = MockResponse()

text_parts = []

if response.candidates:

    for candidate in response.candidates:

        if not candidate.content:
            continue

        if not candidate.content.parts:
            continue

        for part in candidate.content.parts:

            text = getattr(
                part,
                "text",
                None
            )

            if text:
                text_parts.append(text)

text = "".join(text_parts).strip()

usage = getattr(
    response,
    "usage_metadata",
    None
)

prompt_tokens = getattr(
    usage,
    "prompt_token_count",
    0
) or 0

completion_tokens = getattr(
    usage,
    "candidates_token_count",
    0
) or 0

total_tokens = getattr(
    usage,
    "total_token_count",
    0
) or 0

finish_reason = getattr(
    response.candidates[0],
    "finish_reason",
    None
)

if finish_reason is not None:
    finish_reason = str(
        finish_reason
    )


print()
print("================================")
print("GEMINI TOKEN EXTRACTION TEST")
print("================================")

print("Content:", text)
print("Prompt tokens:", prompt_tokens)
print("Completion tokens:", completion_tokens)
print("Total tokens:", total_tokens)
print("Finish reason:", finish_reason)

print()
print("TEST COMPLETE")