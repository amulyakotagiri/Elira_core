from dataclasses import dataclass

from ai.manager.ai_manager import AIManager
from ai.capabilities.capability import Capability
from ai.manager.request import AIRequest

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


@dataclass
class SentenceEditResult:

    original_text: str = ""

    revised_text: str = ""

    success: bool = False

    model: str = ""

    provider: str = ""


class SentenceEditor:

    """
    ELIRA sentence-level controlled prose editor.

    IMPORTANT:

    - Edits ONE sentence at a time.
    - Preserves meaning.
    - Does not create new plot events.
    - Does not change POV.
    - Does not change characters.
    - Uses strict length validation.
    - Rejects fallback models.
    """

    PREFERRED_MODEL = "openai/gpt-oss-20b:free"

    PREFERRED_PROVIDER = "OpenRouter"

    MIN_RATIO = 0.85

    MAX_RATIO = 1.15

    def __init__(self, ai_manager=None):

        self.ai_manager = (
            ai_manager
            or self._create_ai_manager()
        )

    @staticmethod
    def _create_ai_manager():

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

        return AIManager(
            model_registry,
            provider_registry
        )

    def _build_prompt(
        self,
        sentence,
        focus
    ):

        original_words = len(
            sentence.split()
        )

        minimum = max(
            1,
            int(
                original_words
                * self.MIN_RATIO
            )
        )

        maximum = max(
            minimum,
            int(
                original_words
                * self.MAX_RATIO
            )
        )

        return f"""
You are ELIRA's controlled prose editor.

Rewrite ONLY the sentence below.

FOCUS:
{focus}

STRICT RULES:

1. Preserve the exact meaning.
2. Preserve the first-person POV.
3. Preserve all characters.
4. Preserve the action.
5. Do not add new events.
6. Do not remove important information.
7. Do not summarize.
8. Do not expand the scene.
9. Improve grammar and prose clarity.
10. Remove unnecessary repetition.
11. Keep approximately the same length.
12. The original sentence has {original_words} words.
13. The revised sentence MUST contain between
   {minimum} and {maximum} words.
14. Return ONLY the revised sentence.
15. Do not return explanations.
16. Do not return JSON.
17. Do not return quotation marks around the answer.

ORIGINAL SENTENCE:
--------------------------------------------------
{sentence}
--------------------------------------------------
""".strip()

    def edit(
        self,
        sentence,
        focus
    ):

        if not sentence:
            return SentenceEditResult(
                success=False
            )

        original_words = len(
            sentence.split()
        )

        prompt = self._build_prompt(
            sentence,
            focus
        )

        request = AIRequest(
            user_prompt=prompt,
            capability=Capability.LINE_EDITING,
            temperature=0.1,
            max_tokens=120,
            json_mode=False,
            preferred_model=self.PREFERRED_MODEL,
            preferred_provider=self.PREFERRED_PROVIDER
        )

        response = self.ai_manager.generate(
            request
        )

        if response is None:

            return SentenceEditResult(
                original_text=sentence,
                revised_text=sentence,
                success=False
            )

        revised = getattr(
            response,
            "content",
            ""
        )

        revised = str(
            revised or ""
        ).strip()

        model = getattr(
            response,
            "model",
            ""
        )

        provider = getattr(
            response,
            "provider",
            ""
        )

        print()
        print(
            "MODEL RESULT"
        )
        print(
            "Model:",
            model
        )
        print(
            "Provider:",
            provider
        )

        if model != self.PREFERRED_MODEL:

            print(
                "REJECT: Preferred model was not used."
            )

            return SentenceEditResult(
                original_text=sentence,
                revised_text=sentence,
                success=False,
                model=model,
                provider=provider
            )

        if provider != self.PREFERRED_PROVIDER:

            print(
                "REJECT: Preferred provider was not used."
            )

            return SentenceEditResult(
                original_text=sentence,
                revised_text=sentence,
                success=False,
                model=model,
                provider=provider
            )

        if not revised:

            return SentenceEditResult(
                original_text=sentence,
                revised_text=sentence,
                success=False,
                model=model,
                provider=provider
            )

        revised_words = len(
            revised.split()
        )

        ratio = (
            revised_words
            / original_words
        )

        print(
            "Original words:",
            original_words
        )

        print(
            "AI words:",
            revised_words
        )

        print(
            "Length ratio:",
            f"{ratio:.3f}"
        )

        if (
            ratio < self.MIN_RATIO
            or ratio > self.MAX_RATIO
        ):

            print(
                "REJECT: Sentence length outside safe range."
            )

            return SentenceEditResult(
                original_text=sentence,
                revised_text=sentence,
                success=False,
                model=model,
                provider=provider
            )

        return SentenceEditResult(
            original_text=sentence,
            revised_text=revised,
            success=True,
            model=model,
            provider=provider
        )


if __name__ == "__main__":

    print()
    print(
        "========================================"
    )

    print(
        "ELIRA SENTENCE EDITOR TEST"
    )

    print(
        "========================================"
    )

    sentence = (
        "The corridor began to wind and twist, "
        "leading us deeper into the bowels of "
        "Aetheria, and I couldn't shake the "
        "feeling that we were being herded "
        "towards some unknown fate."
    )

    print()
    print(
        "Original:"
    )

    print(sentence)

    editor = SentenceEditor()

    print()
    print(
        "Sending sentence to preferred AI..."
    )

    result = editor.edit(
        sentence,
        (
            "Improve prose clarity, reduce "
            "repetition, and make the sentence "
            "more direct while preserving its "
            "dark-fantasy atmosphere."
        )
    )

    print()
    print(
        "========================================"
    )

    print(
        "RESULT"
    )

    print(
        "========================================"
    )

    print()
    print(
        "Success:",
        result.success
    )

    print(
        "Original:"
    )

    print(
        result.original_text
    )

    print()
    print(
        "Revised:"
    )

    print(
        result.revised_text
    )