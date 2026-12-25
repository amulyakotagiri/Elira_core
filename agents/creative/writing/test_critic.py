from ai.manager.ai_manager import AIManager
from ai.models.registry import ModelRegistry
from ai.providers.registry import ProviderRegistry

from ai.providers.openrouter.provider import OpenRouterProvider
from ai.providers.openrouter.register import OpenRouterRegistrar

from ai.providers.gemini.provider import GeminiProvider
from ai.providers.gemini.register import GeminiRegistrar

from ai.providers.groq.provider import GroqProvider
from ai.providers.groq.register import GroqRegistrar

from ai.providers.huggingface.provider import HuggingFaceProvider
from ai.providers.huggingface.register import HuggingFaceRegistrar

from writing.writing_critic import WritingCritic


# ============================================================
# MODEL REGISTRY
# ============================================================

model_registry = ModelRegistry()


OpenRouterRegistrar().register(
    model_registry
)

GeminiRegistrar().register(
    model_registry
)

GroqRegistrar().register(
    model_registry
)

HuggingFaceRegistrar().register(
    model_registry
)


# ============================================================
# PROVIDER REGISTRY
# ============================================================

provider_registry = ProviderRegistry()


provider_registry.register(
    OpenRouterProvider()
)

provider_registry.register(
    GeminiProvider()
)

provider_registry.register(
    GroqProvider()
)

provider_registry.register(
    HuggingFaceProvider()
)


# ============================================================
# AI MANAGER
# ============================================================

ai_manager = AIManager(
    model_registry,
    provider_registry
)


# ============================================================
# WRITING CRITIC
# ============================================================

critic = WritingCritic(
    ai_manager
)


# ============================================================
# SAMPLE WRITING
# ============================================================

text = """
The castle stood beneath the blood-red moon,
its ancient towers disappearing into the mist.

I stepped toward the enormous doors.
I knew I should turn back, but something
inside the castle seemed to be calling my name.

The wind grew colder as I touched the handle.
For a moment, I wondered whether I would
ever see daylight again.
"""


project_context = """
Project: ELIRA Novel
Genre: Dark Fantasy
POV: First Person
Tense: Past
Tone: Dark and atmospheric
"""


# ============================================================
# RUN CRITIC
# ============================================================

print()
print("================================")
print("ELIRA AI WRITING CRITIC")
print("================================")

result = critic.critique(
    text,
    project_context
)


print()
print(
    "Overall Score:",
    result.overall_score,
    "/ 10"
)


print()
print("STRENGTHS")

for item in result.strengths:
    print("-", item)


print()
print("WEAKNESSES")

for item in result.weaknesses:
    print("-", item)


print()
print("PACING")

print(result.pacing)


print()
print("CHARACTER")

print(result.character)


print()
print("DIALOGUE")

print(result.dialogue)


print()
print("PROSE")

print(result.prose)


print()
print("WORLD-BUILDING")

print(result.world_building)


print()
print("CONSISTENCY")

print(result.consistency)


print()
print("ACTIONABLE SUGGESTIONS")

for item in result.suggestions:
    print("-", item)


print()
print("AUTHOR GROWTH")

print(result.author_growth)


print()
print("================================")
print("TEST COMPLETE")
print("================================")