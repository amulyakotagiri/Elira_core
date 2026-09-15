from pathlib import Path
import sys

from ai.manager.ai_manager import AIManager
from ai.models.registry import ModelRegistry
from ai.providers.ollama.provider import OllamaProvider
from ai.providers.registry import ProviderRegistry

from ai.providers.groq.register import GroqRegistrar
from ai.providers.gemini.register import GeminiRegistrar
from ai.providers.openrouter.register import OpenRouterRegistrar
from ai.providers.huggingface.register import HuggingFaceRegistrar
from ai.providers.ollama.register import OllamaRegistrar

from writing.paragraph_ai_editor import ParagraphAIEditor


MIN_RATIO = 0.85
MAX_RATIO = 1.15

# Only paragraphs that clearly benefit from editing should be sent to AI.
MIN_PARAGRAPH_WORDS = 80


class ChapterRevisionEngine:
    """
    Safe reusable chapter revision pipeline for ELIRA.

    Pipeline:

        Input Chapter
             |
             v
        Paragraph Split
             |
             v
        Duplicate Detection
             |
             v
        Paragraph Screening
             |
             +---- No editing needed ----> Keep original
             |
             v
        AI Paragraph Editor
             |
             v
        Length Safety Check
             |
             +---- Reject ----> Keep original
             |
             v
        Candidate Revision
             |
             v
        Output Revision

    The original input file is NEVER modified.
    """

    def __init__(self):

        # -------------------------------------------------
        # MODEL REGISTRY
        # -------------------------------------------------

        self.model_registry = ModelRegistry()

        # -------------------------------------------------
        # PROVIDER REGISTRY
        # -------------------------------------------------

        self.provider_registry = ProviderRegistry()

        # -------------------------------------------------
        # REGISTER PROVIDERS
        # -------------------------------------------------

        GroqRegistrar().register(
            self.model_registry
        )

        GeminiRegistrar().register(
            self.model_registry
        )

        OpenRouterRegistrar().register(
            self.model_registry
        )

        HuggingFaceRegistrar().register(
            self.model_registry
        )

        OllamaRegistrar().register(
            self.model_registry
        )

                # -------------------------------------------------
        # PARAGRAPH AI EDITOR
        # -------------------------------------------------

        self.editor = ParagraphAIEditor(
            ai_manager=AIManager(
                self.model_registry,
                self.provider_registry
            )
        )

        # -------------------------------------------------
        # REGISTER PROVIDERS IN PROVIDER REGISTRY
        # -------------------------------------------------

        from ai.providers.groq.provider import GroqProvider
        from ai.providers.gemini.provider import GeminiProvider
        from ai.providers.openrouter.provider import OpenRouterProvider
        from ai.providers.huggingface.provider import HuggingFaceProvider
        from ai.providers.ollama.provider import OllamaProvider

        self.provider_registry.register(
            GroqProvider()
        )

        self.provider_registry.register(
            GeminiProvider()
        )

        self.provider_registry.register(
            OpenRouterProvider()
        )

        self.provider_registry.register(
            HuggingFaceProvider()
        )

        self.provider_registry.register(
            OllamaProvider()
        )

    # =====================================================
    # LOAD CHAPTER
    # =====================================================

    def load_chapter(self, path):

        path = Path(path)

        if not path.exists():

            raise FileNotFoundError(
                f"Chapter file not found: {path}"
            )

        text = path.read_text(
            encoding="utf-8"
        )

        paragraphs = [
            p.strip()
            for p in text.split("\n\n")
            if p.strip()
        ]

        return paragraphs

    # =====================================================
    # SAVE CHAPTER
    # =====================================================

    def save_chapter(
        self,
        paragraphs,
        output_path
    ):

        output_path = Path(
            output_path
        )

        output_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        text = "\n\n".join(
            paragraphs
        )

        output_path.write_text(
            text,
            encoding="utf-8"
        )

    # =====================================================
    # WORD COUNT
    # =====================================================

    def word_count(
        self,
        text
    ):

        return len(
            text.split()
        )

    # =====================================================
    # DUPLICATE DETECTION
    # =====================================================

    def find_duplicates(
        self,
        paragraphs
    ):

        seen = {}

        duplicates = []

        for index, paragraph in enumerate(
            paragraphs,
            start=1
        ):

            normalized = " ".join(
                paragraph.lower().split()
            )

            if normalized in seen:

                duplicates.append(
                    (
                        seen[normalized],
                        index
                    )
                )

            else:

                seen[normalized] = index

        return duplicates

    # =====================================================
    # DUPLICATE CLEANUP
    # =====================================================

    def remove_duplicate_paragraphs(
        self,
        paragraphs
    ):

        seen = set()

        cleaned = []

        removed = []

        for index, paragraph in enumerate(
            paragraphs,
            start=1
        ):

            normalized = " ".join(
                paragraph.lower().split()
            )

            if normalized in seen:

                removed.append(
                    index
                )

                continue

            seen.add(
                normalized
            )

            cleaned.append(
                paragraph
            )

        return cleaned, removed

    # =====================================================
    # PARAGRAPH SCREENING
    # =====================================================

    def should_edit(
        self,
        paragraph,
        index
    ):

        words = self.word_count(
            paragraph
        )

        # Very short paragraphs should not be
        # automatically rewritten.

        if words < MIN_PARAGRAPH_WORDS:

            print(
                f"Paragraph {index}: "
                f"SKIP - only {words} words."
            )

            return False

        return True

    # =====================================================
    # SAFE AI EDIT
    # =====================================================

    def edit_paragraph(
        self,
        paragraph,
        index,
        protected_paragraphs=None
    ):

        if protected_paragraphs is None:
            protected_paragraphs = set()

        # -------------------------------------------------
        # PROTECTED PARAGRAPH
        # -------------------------------------------------

        if index in protected_paragraphs:

            print()
            print("=" * 60)
            print(f"EDITING PARAGRAPH {index}")
            print("=" * 60)

            print(
                f"Paragraph {index}: "
                "PROTECTED - ORIGINAL PRESERVED"
            )

            return paragraph, False

        original_words = self.word_count(
            paragraph
        )

        print()
        print(
            "=" * 60
        )

        print(
            f"EDITING PARAGRAPH {index}"
        )

        print(
            "=" * 60
        )

        print(
            "Original words:",
            original_words
        )

        if not self.should_edit(
            paragraph,
            index
        ):

            return paragraph, False

        print(
            "Sending paragraph to AI editor..."
        )

        result = self.editor.edit(
            paragraph,
            focus="prose clarity, flow, readability, grammar, and narrative style"
        )

        # -------------------------------------------------
        # AI FAILURE
        # -------------------------------------------------

        if not result.success:

            print(
                "AI EDIT FAILED"
            )

            print(
                "Original paragraph preserved."
            )

            return paragraph, False

        revised = (
            result.revised_text or ""
        ).strip()

        if not revised:

            print(
                "AI returned empty text."
            )

            print(
                "Original paragraph preserved."
            )

            return paragraph, False

        # -------------------------------------------------
        # WORD COUNT SAFETY
        # -------------------------------------------------

        revised_words = self.word_count(
            revised
        )

        ratio = (
            revised_words
            / original_words
        )

        print()
        print(
            "SAFETY CHECK"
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

        # -------------------------------------------------
        # LENGTH VALIDATION
        # -------------------------------------------------

        if (
            ratio < MIN_RATIO
            or ratio > MAX_RATIO
        ):

            print(
                "REJECTED"
            )

            print(
                f"Allowed ratio: "
                f"{MIN_RATIO} - {MAX_RATIO}"
            )

            print(
                "Original paragraph preserved."
            )

            return paragraph, False

        # -------------------------------------------------
        # NO CHANGE
        # -------------------------------------------------

        if revised.strip() == paragraph.strip():

            print(
                "NO CHANGE"
            )

            return paragraph, False

        # -------------------------------------------------
        # ACCEPT
        # -------------------------------------------------

        print(
            "ACCEPTED"
        )

        return revised, True

    # =====================================================
    # RUN REVISION
    # =====================================================

    def run(
        self,
        input_path,
        output_path,
        protected_paragraphs=None
    ):

        if protected_paragraphs is None:
            protected_paragraphs = {19, 20}

        print()
        print(
            "=" * 60
        )

        print(
            "ELIRA REUSABLE CHAPTER REVISION ENGINE"
        )

        print(
            "=" * 60
        )

        # -------------------------------------------------
        # LOAD
        # -------------------------------------------------

        paragraphs = self.load_chapter(
            input_path
        )

        original_paragraph_count = len(
            paragraphs
        )

        original_word_count = sum(
            self.word_count(p)
            for p in paragraphs
        )

        print()
        print(
            "INPUT"
        )

        print(
            "-" * 60
        )

        print(
            "File:",
            input_path
        )

        print(
            "Paragraphs:",
            original_paragraph_count
        )

        print(
            "Words:",
            original_word_count
        )

        # -------------------------------------------------
        # DUPLICATE ANALYSIS
        # -------------------------------------------------

        print()
        print(
            "DUPLICATE ANALYSIS"
        )

        print(
            "-" * 60
        )

        duplicates = self.find_duplicates(
            paragraphs
        )

        if duplicates:

            for first, duplicate in duplicates:

                print(
                    f"Duplicate paragraph: "
                    f"{duplicate} "
                    f"(same as {first})"
                )

        else:

            print(
                "No duplicate paragraphs detected."
            )

        # -------------------------------------------------
        # REMOVE DUPLICATES
        # -------------------------------------------------

        cleaned, removed = (
            self.remove_duplicate_paragraphs(
                paragraphs
            )
        )

        if removed:

            print()
            print(
                "DUPLICATE CLEANUP"
            )

            print(
                "Removed paragraphs:",
                removed
            )

        print()
        print(
            "AFTER DUPLICATE CLEANUP"
        )

        print(
            "Paragraphs:",
            len(cleaned)
        )

        print(
            "Words:",
            sum(
                self.word_count(p)
                for p in cleaned
            )
        )

        # -------------------------------------------------
        # EDIT PARAGRAPHS
        # -------------------------------------------------

        revised_paragraphs = []

        changed = []

        for index, paragraph in enumerate(
            cleaned,
            start=1
        ):

            revised, was_changed = (
                self.edit_paragraph(
                    paragraph,
                    index,
                    protected_paragraphs
                )
            )

            revised_paragraphs.append(
                revised
            )

            if was_changed:

                changed.append(
                    index
                )

        # -------------------------------------------------
        # FINAL SAFETY CHECK
        # -------------------------------------------------

        final_word_count = sum(
            self.word_count(p)
            for p in revised_paragraphs
        )

        chapter_ratio = (
            final_word_count
            / original_word_count
        )

        print()
        print(
            "=" * 60
        )

        print(
            "FINAL SAFETY VERIFICATION"
        )

        print(
            "=" * 60
        )

        print(
            "Original paragraphs:",
            original_paragraph_count
        )

        print(
            "Final paragraphs:",
            len(revised_paragraphs)
        )

        print(
            "Original words:",
            original_word_count
        )

        print(
            "Final words:",
            final_word_count
        )

        print(
            "Changed paragraphs:",
            changed
        )

        print(
            "Chapter word ratio:",
            f"{chapter_ratio:.3f}"
        )

        # -------------------------------------------------
        # SAVE
        # -------------------------------------------------

        self.save_chapter(
            revised_paragraphs,
            output_path
        )

        print()
        print(
            "=" * 60
        )

        print(
            "REVISION COMPLETE"
        )

        print(
            "=" * 60
        )

        print(
            "Output:",
            output_path
        )

        print()
        print(
            "ORIGINAL FILE:"
        )

        print(
            "NOT MODIFIED"
        )

        print()
        print(
            "IMPORTANT:"
        )

        print(
            "Review the output before treating it as FINAL."
        )


# =========================================================
# COMMAND LINE ENTRY
# =========================================================

def main():

    if len(sys.argv) < 3:

        print()
        print("Usage:")
        print(
            "python -m writing.chapter_revision "
            "<input_file> <output_file> "
            "[--protect 1,2,3]"
        )

        print()

        print("Examples:")

        print(
            'python -m writing.chapter_revision '
            '"input.txt" '
            '"output\\revisions\\chapter_FINAL.txt"'
        )

        print(
            'python -m writing.chapter_revision '
            '"input.txt" '
            '"output\\revisions\\chapter_FINAL.txt" '
            '--protect 5,12,18'
        )

        return

    input_file = sys.argv[1]

    output_file = sys.argv[2]

    protected_paragraphs = None

    # -----------------------------------------------------
    # OPTIONAL --protect
    # -----------------------------------------------------

    if "--protect" in sys.argv:

        protect_index = sys.argv.index("--protect")

        if protect_index + 1 >= len(sys.argv):

            raise ValueError(
                "--protect requires paragraph numbers."
            )

        raw = sys.argv[
            protect_index + 1
        ].strip()

        if not raw:

            raise ValueError(
                "--protect cannot be empty."
            )

        try:

            protected_paragraphs = {
                int(value.strip())
                for value in raw.split(",")
                if value.strip()
            }

        except ValueError:

            raise ValueError(
                "Invalid --protect value. "
                "Use format: --protect 5,12,18"
            )

        if any(
            number <= 0
            for number in protected_paragraphs
        ):

            raise ValueError(
                "Protected paragraph numbers "
                "must be positive."
            )

    engine = ChapterRevisionEngine()

    engine.run(
        input_file,
        output_file,
        protected_paragraphs=protected_paragraphs
    )


if __name__ == "__main__":

    main()