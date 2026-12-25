from dataclasses import dataclass

from ai.manager.ai_manager import AIManager
from ai.manager.request import AIRequest
from ai.capabilities.capability import Capability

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

from ai.providers.huggingface.provider import HuggingFaceProvider
from ai.providers.huggingface.register import HuggingFaceRegistrar

from ai.providers.ollama.provider import OllamaProvider
from ai.providers.ollama.register import OllamaRegistrar


# ============================================================
# RESULT
# ============================================================

@dataclass
class ParagraphAIEditResult:

    original_text: str = ""

    revised_text: str = ""

    success: bool = False


# ============================================================
# AI MANAGER CREATION
# ============================================================

def create_ai_manager():

    model_registry = ModelRegistry()

    # --------------------------------------------------------
    # REGISTER ALL MODELS
    # --------------------------------------------------------

    # OpenRouter
    OpenRouterRegistrar().register(
        model_registry
    )

    # Gemini
    GeminiRegistrar().register(
        model_registry
    )

    # Groq
    GroqRegistrar().register(
        model_registry
    )

    # HuggingFace
    HuggingFaceRegistrar().register(
        model_registry
    )

    # Ollama
    OllamaRegistrar().register(
        model_registry
    )

    # --------------------------------------------------------
    # PROVIDERS
    # --------------------------------------------------------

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

    provider_registry.register(
        OllamaProvider()
    )

    # --------------------------------------------------------
    # AI MANAGER
    # --------------------------------------------------------

    return AIManager(
        model_registry,
        provider_registry
    )


# ============================================================
# PARAGRAPH AI EDITOR
# ============================================================

class ParagraphAIEditor:

    """
    Safe AI paragraph editor.

    PRIMARY MODEL:
        Groq / openai/gpt-oss-120b

    FALLBACKS:
        HuggingFace / openai/gpt-oss-120b:fastest
        Ollama / qwen3:8b
        Other registered models

    Safety:
        - Preserves meaning
        - Preserves characters
        - Preserves POV
        - Preserves events
        - Prevents massive shortening
        - Prevents massive expansion
        - Rejects empty responses
    """

    def __init__(
        self,
        ai_manager=None
    ):

        self.ai_manager = (
            ai_manager
            or create_ai_manager()
        )

    # ========================================================
    # BUILD PROMPT
    # ========================================================

    def _build_prompt(
        self,
        paragraph,
        focus
    ):

        original_words = len(
            paragraph.split()
        )

        minimum_words = max(
            1,
            int(original_words * 0.85)
        )

        maximum_words = max(
            minimum_words,
            int(original_words * 1.15)
        )

        return f"""
You are ELIRA's professional fiction line editor.

Edit ONLY the paragraph provided below.

Your job is to improve the prose while preserving the
original story exactly.

PRIMARY FOCUS:
{focus}

IMPORTANT RULES:

1. Preserve the original meaning.
2. Preserve every character.
3. Preserve the original point of view.
4. Preserve the same tense.
5. Preserve the same scene.
6. Preserve all actions.
7. Preserve all events.
8. Preserve important sensory details.
9. Preserve the dark-fantasy atmosphere.
10. Do not add new plot events.
11. Do not invent new characters.
12. Do not remove important information.
13. Do not summarize.
14. Do not dramatically shorten the paragraph.
15. Do not expand the scene.
16. Improve sentence structure.
17. Fix run-on sentences.
18. Improve readability and rhythm.
19. Remove unnecessary repetition.
20. Keep the author's style and tone.
21. Return ONLY the complete revised paragraph.
22. Do not explain your changes.
23. Do not add headings.
24. Do not return JSON.
25. Do not use markdown.
26. Do not put quotation marks around the entire response.

LENGTH REQUIREMENT:

Original word count:
{original_words}

The revised paragraph MUST contain between:

{minimum_words} and {maximum_words} words.

This requirement is mandatory.

Do not summarize the paragraph to satisfy the
length requirement.

Rewrite the existing material instead.

FOCUS:
{focus}

ORIGINAL PARAGRAPH:
--------------------------------------------------
{paragraph}
--------------------------------------------------

Return ONLY the complete revised paragraph.
""".strip()

    # ========================================================
    # EDIT
    # ========================================================

    def edit(
        self,
        paragraph,
        focus
    ):

        if not paragraph:

            return ParagraphAIEditResult(
                success=False
            )

        paragraph = paragraph.strip()

        prompt = self._build_prompt(
            paragraph,
            focus
        )

        # ----------------------------------------------------
        # AI REQUEST
        # ----------------------------------------------------

        request = AIRequest(

            user_prompt=prompt,

            capability=Capability.LINE_EDITING,

            temperature=0.1,

            # Enough for a complete paragraph,
            # while preventing uncontrolled output.
            max_tokens=700,

            json_mode=False,

            # ------------------------------------------------
            # PRIMARY MODEL
            # ------------------------------------------------

            preferred_model="openai/gpt-oss-120b",

            preferred_provider="Groq"
        )

        print()
        print(
            "Sending paragraph to AI editor..."
        )

        print()

        # ----------------------------------------------------
        # GENERATE
        # ----------------------------------------------------

        response = self.ai_manager.generate(
            request
        )

        if response is None:

            print(
                "ERROR: AI returned no response."
            )

            return ParagraphAIEditResult(
                original_text=paragraph,
                revised_text=paragraph,
                success=False
            )

        # ----------------------------------------------------
        # GET RESPONSE TEXT
        # ----------------------------------------------------

        raw = getattr(
            response,
            "content",
            ""
        )

        if not isinstance(
            raw,
            str
        ):

            raw = str(
                raw or ""
            )

        revised = raw.strip()

        # ----------------------------------------------------
        # EMPTY RESPONSE
        # ----------------------------------------------------

        if not revised:

            print(
                "ERROR: AI returned empty content."
            )

            return ParagraphAIEditResult(
                original_text=paragraph,
                revised_text=paragraph,
                success=False
            )

        # ====================================================
        # CLEAN COMMON AI WRAPPERS
        # ====================================================

        if revised.startswith(
            "```"
        ):

            lines = revised.splitlines()

            if (
                len(lines) >= 3
                and lines[0].startswith("```")
                and lines[-1].strip() == "```"
            ):

                revised = "\n".join(
                    lines[1:-1]
                ).strip()

        # ====================================================
        # REMOVE ACCIDENTAL PREFIXES
        # ====================================================

        prefixes = [
            "Revised paragraph:",
            "REVISED PARAGRAPH:",
            "Revised:",
            "REVISED:"
        ]

        for prefix in prefixes:

            if revised.startswith(prefix):

                revised = (
                    revised[
                        len(prefix):
                    ]
                    .strip()
                )

                break

        # ====================================================
        # WORD COUNT
        # ====================================================

        original_words = len(
            paragraph.split()
        )

        revised_words = len(
            revised.split()
        )

        if original_words == 0:

            return ParagraphAIEditResult(
                original_text=paragraph,
                revised_text=paragraph,
                success=False
            )

        ratio = (
            revised_words
            / original_words
        )

        print()
        print(
            "PARAGRAPH EDIT LENGTH CHECK"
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
            "Ratio:",
            f"{ratio:.3f}"
        )

        # ====================================================
        # SAFETY LIMIT
        # ====================================================

        if (
            ratio < 0.85
            or ratio > 1.15
        ):

            print()
            print(
                "Paragraph edit rejected."
            )

            print(
                "Allowed ratio: 0.85 - 1.15"
            )

            return ParagraphAIEditResult(
                original_text=paragraph,
                revised_text=paragraph,
                success=False
            )

        # ====================================================
        # SUCCESS
        # ====================================================

        print()
        print(
            "Paragraph edit accepted."
        )

        return ParagraphAIEditResult(
            original_text=paragraph,
            revised_text=revised,
            success=True
        )


# ============================================================
# TEST
# ============================================================

if __name__ == "__main__":

    print()
    print(
        "========================================"
    )

    print(
        "ELIRA PARAGRAPH AI EDITOR TEST"
    )

    print(
        "========================================"
    )

    paragraph = (
        "I stumbled through the crumbling archway, "
        "my boots scraping against broken stone as "
        "the weight of the tower above groaned and "
        "shifted, and I forced myself not to look down "
        "at the dizzying drop to the forest floor below, "
        "my pulse hammering in my ears like a trapped bird."
    )

    print()
    print("Original:")
    print(paragraph)

    editor = ParagraphAIEditor()

    result = editor.edit(
        paragraph,
        (
            "Improve sentence structure, "
            "remove the run-on construction, "
            "and preserve the tense dark-fantasy atmosphere."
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

    print()
    print(
        "Original words:",
        len(
            result.original_text.split()
        )
    )

    print(
        "Revised words:",
        len(
            result.revised_text.split()
        )
    )

    print()
    print("Revised:")

    print(
        result.revised_text
    )

    print()
    print(
        "========================================"
    )