from dataclasses import dataclass, field
import re

from ai.manager.ai_manager import AIManager
from ai.capabilities.capability import Capability
from ai.manager.request import AIRequest


@dataclass
class RevisionResult:

    original_text: str = ""

    revised_text: str = ""

    changes: list[str] = field(
        default_factory=list
    )

    improvement_focus: list[str] = field(
        default_factory=list
    )

    success: bool = False

    original_word_count: int = 0

    revised_word_count: int = 0

    length_ratio: float = 0.0


class RevisionEngine:

    """
    Controlled manuscript revision engine.

    The AI must edit the existing chapter rather than
    expand, summarize, or rewrite the story.
    """

    def __init__(
        self,
        ai_manager=None,
        project_context=""
    ):

        self.ai_manager = (
            ai_manager
            or AIManager()
        )

        self.project_context = (
            project_context
            or ""
        )

    # =========================================================
    # GET CHAPTER
    # =========================================================

    def _get_chapter_content(
        self,
        chapter
    ):

        if chapter is None:
            return ""

        draft = getattr(
            chapter,
            "draft",
            ""
        )

        if isinstance(
            draft,
            str
        ) and draft.strip():

            return draft.strip()

        content = getattr(
            chapter,
            "content",
            ""
        )

        if isinstance(
            content,
            str
        ):

            return content.strip()

        return ""

    # =========================================================
    # WORD COUNT
    # =========================================================

    def _word_count(
        self,
        text
    ):

        return len(
            text.split()
        ) if text else 0

    # =========================================================
    # BUILD PROMPT
    # =========================================================

    def _build_prompt(
        self,
        chapter,
        critique
    ):

        chapter_text = self._get_chapter_content(
            chapter
        )

        chapter_number = getattr(
            chapter,
            "number",
            ""
        )

        chapter_title = getattr(
            chapter,
            "title",
            f"Chapter {chapter_number}"
        )

        original_words = self._word_count(
            chapter_text
        )

        weaknesses = "\n".join(
            f"- {x}"
            for x in critique.weaknesses
        )

        if not weaknesses:
            weaknesses = "- No weaknesses supplied."

        strengths = "\n".join(
            f"- {x}"
            for x in critique.strengths
        )

        if not strengths:
            strengths = "- Preserve existing strengths."

        suggestions = "\n".join(
            f"- {x}"
            for x in critique.suggestions
        )

        if not suggestions:
            suggestions = (
                "- Use the weaknesses above as the "
                "primary revision instructions."
            )

        prompt = f"""
ELIRA CONTROLLED MANUSCRIPT EDITOR

You are editing an existing manuscript.

This is NOT creative rewriting.

This is NOT story expansion.

This is NOT summarization.

Your task is to perform a LIGHT SECOND-DRAFT EDIT.

==================================================
ORIGINAL LENGTH
==================================================

The original chapter contains approximately:

{original_words} words.

The revised chapter MUST remain close to this length.

TARGET:

90% to 105% of original length.

Do NOT exceed 105%.

Do NOT reduce below 90%.

For this chapter, stay approximately between:

{int(original_words * 0.90)}
and
{int(original_words * 1.05)}
words.

==================================================
MOST IMPORTANT RULE
==================================================

EDIT THE EXISTING SENTENCES.

Do not generate additional scenes.

Do not add long descriptions.

Do not expand the story.

Do not create new plot events.

Do not add paragraphs unless absolutely necessary.

If dialogue is missing, add only a few SHORT lines.

==================================================
PRESERVE THE STORY
==================================================

You MUST preserve:

- all major scenes
- all major plot events
- John
- Alice
- the prison escape
- the monster encounter
- the underground environment
- important Aetheria details
- the existing POV
- chronology
- the chapter's ending
- the chapter's narrative purpose

Do NOT:

- rewrite the story from scratch
- create a different version of events
- remove major scenes
- summarize scenes
- invent new characters
- invent a new ending
- change the narrator
- change POV
- add unrelated world-building
- explain your edits

==================================================
REVISION PRIORITIES
==================================================

Fix these issues from the critique:

WEAKNESSES:

{weaknesses}

SUGGESTIONS:

{suggestions}

PACING:

{critique.pacing}

CHARACTER:

{critique.character}

DIALOGUE:

{critique.dialogue}

PROSE:

{critique.prose}

WORLD-BUILDING:

{critique.world_building}

CONSISTENCY:

{critique.consistency}

AUTHOR GROWTH:

{critique.author_growth}

==================================================
EDITING RULES
==================================================

1. Remove accidental duplicate sentences.

2. Remove accidental duplicate paragraphs.

3. Break extremely long sentences into shorter sentences.

4. Keep approximately the same amount of story information.

5. Replace repetitive wording instead of adding new description.

6. Add only 2-4 short dialogue exchanges if dialogue is missing.

7. Give Alice slightly more agency using brief actions
   or reactions already consistent with the scene.

8. Remove unnecessary filter phrases such as:
   "I could feel"
   "I could hear"
   "I could see"

   only when doing so improves the sentence.

9. Keep the dark fantasy atmosphere.

10. Keep the original sequence of events.

11. Do not turn the manuscript into an outline.

12. Do not expand paragraphs simply because more detail
    could be added.

==================================================
KNOWN STRENGTHS
==================================================

{strengths}

Preserve these strengths.

==================================================
PROJECT CONTEXT
==================================================

{self.project_context}

==================================================
CHAPTER
==================================================

Chapter {chapter_number}: {chapter_title}

==================================================
ORIGINAL MANUSCRIPT
==================================================

{chapter_text}

==================================================
FINAL OUTPUT RULE
==================================================

Return ONLY the edited manuscript.

No explanation.

No critique.

No bullet points.

No "Revised Chapter" heading.

No notes.

No summary.

EDIT THE ORIGINAL.

Do not write a new chapter.

Keep the revised manuscript between
90% and 105% of the original word count.
"""

        return prompt.strip()

    # =========================================================
    # CLEAN OUTPUT
    # =========================================================

    def _clean_output(
        self,
        text
    ):

        if not text:
            return ""

        text = str(
            text
        ).strip()

        text = re.sub(
            r"^```(?:text|markdown)?\s*",
            "",
            text,
            flags=re.IGNORECASE
        )

        text = re.sub(
            r"\s*```$",
            "",
            text
        )

        prefixes = [
            "Revised Chapter:",
            "Revised Chapter",
            "Here is the revised chapter:",
            "Here is the revised version:"
        ]

        for prefix in prefixes:

            if text.lower().startswith(
                prefix.lower()
            ):

                text = text[
                    len(prefix):
                ].strip()

        return text.strip()

    # =========================================================
    # LENGTH CHECK
    # =========================================================

    def _validate_length(
        self,
        original,
        revised
    ):

        original_words = self._word_count(
            original
        )

        revised_words = self._word_count(
            revised
        )

        if original_words == 0:
            return False

        ratio = (
            revised_words
            / original_words
        )

        return (
            0.90 <= ratio <= 1.05
        )

    # =========================================================
    # REVISE
    # =========================================================

    def revise_chapter(
        self,
        chapter,
        critique
    ):

        original = self._get_chapter_content(
            chapter
        )

        original_words = self._word_count(
            original
        )

        if not original:

            return RevisionResult(
                success=False
            )

        if critique is None:

            return RevisionResult(
                original_text=original,
                revised_text=original,
                success=False,
                original_word_count=original_words,
                revised_word_count=original_words,
                length_ratio=1.0
            )

        prompt = self._build_prompt(
            chapter,
            critique
        )

        request = AIRequest(
            user_prompt=prompt,
            capability=Capability.STRUCTURAL_EDITING,
            temperature=0.25,
            max_tokens=8192
        )

        response = self.ai_manager.generate(
            request
        )

        if response is None:

            return RevisionResult(
                original_text=original,
                revised_text=original,
                success=False,
                original_word_count=original_words,
                revised_word_count=original_words,
                length_ratio=1.0
            )

        revised = getattr(
            response,
            "content",
            ""
        )

        revised = self._clean_output(
            revised
        )

        if not revised:

            return RevisionResult(
                original_text=original,
                revised_text=original,
                success=False,
                original_word_count=original_words,
                revised_word_count=original_words,
                length_ratio=1.0
            )

        revised_words = self._word_count(
            revised
        )

        ratio = (
            revised_words
            / original_words
        )

        print()
        print("REVISION LENGTH CHECK")
        print(
            "Original words:",
            original_words
        )
        print(
            "AI revised words:",
            revised_words
        )
        print(
            "Length ratio:",
            f"{ratio:.3f}"
        )

        # -----------------------------------------------------
        # SAFETY CHECK
        # -----------------------------------------------------

        if not self._validate_length(
            original,
            revised
        ):

            print()
            print(
                "WARNING: Revision rejected."
            )

            print(
                "Required ratio: 0.90 - 1.05"
            )

            print(
                "Original chapter preserved."
            )

            return RevisionResult(
                original_text=original,
                revised_text=original,
                success=False,
                original_word_count=original_words,
                revised_word_count=original_words,
                length_ratio=1.0,
                changes=list(
                    critique.suggestions
                ),
                improvement_focus=[
                    "Pacing",
                    "Dialogue",
                    "Character agency",
                    "Prose",
                    "Consistency",
                    "World-building"
                ]
            )

        return RevisionResult(
            original_text=original,
            revised_text=revised,
            success=True,
            changes=list(
                critique.suggestions
            ),
            improvement_focus=[
                "Pacing",
                "Dialogue",
                "Character agency",
                "Prose",
                "Consistency",
                "World-building"
            ],
            original_word_count=original_words,
            revised_word_count=revised_words,
            length_ratio=ratio
        )
