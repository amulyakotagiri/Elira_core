from dataclasses import dataclass

from ai.manager.ai_manager import AIManager
from ai.capabilities.capability import Capability
from ai.manager.request import AIRequest


@dataclass
class ControlledEditResult:

    original_text: str = ""

    revised_text: str = ""

    success: bool = False

    original_words: int = 0

    revised_words: int = 0

    length_ratio: float = 0.0


class ControlledChapterEditor:

    """
    Controlled manuscript editor.

    Uses a RevisionPlan to edit an existing chapter.

    The editor is deliberately instructed to preserve
    the original story instead of generating a new one.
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
    # CHAPTER CONTENT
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

        if not text:
            return 0

        return len(
            text.split()
        )

    # =========================================================
    # BUILD PROMPT
    # =========================================================

    def _build_prompt(
        self,
        chapter,
        plan
    ):

        original = self._get_chapter_content(
            chapter
        )

        number = getattr(
            chapter,
            "number",
            ""
        )

        title = getattr(
            chapter,
            "title",
            f"Chapter {number}"
        )

        original_words = self._word_count(
            original
        )

        priorities = "\n".join(
            f"- {x}"
            for x in plan.priorities
        )

        problems = "\n".join(
            f"- {x}"
            for x in plan.problems
        )

        actions = "\n".join(
            f"- {x}"
            for x in plan.actions
        )

        dialogue = "\n".join(
            f"- {x}"
            for x in plan.dialogue_changes
        )

        character = "\n".join(
            f"- {x}"
            for x in plan.character_changes
        )

        prose = "\n".join(
            f"- {x}"
            for x in plan.prose_changes
        )

        pacing = "\n".join(
            f"- {x}"
            for x in plan.pacing_changes
        )

        prompt = f"""
ELIRA CONTROLLED CHAPTER EDITOR

You are editing an existing manuscript.

This is a LINE/DEVELOPMENTAL EDIT.

It is NOT a rewrite from scratch.

It is NOT a summary.

It is NOT a new story.

==================================================
ORIGINAL LENGTH
==================================================

Original word count:

{original_words}

Keep the revised chapter between:

90% and 105%

of the original length.

Target range:

{int(original_words * 0.90)}
-
{int(original_words * 1.05)}

DO NOT exceed this range.

==================================================
MOST IMPORTANT RULE
==================================================

EDIT THE ORIGINAL TEXT.

Do not replace the manuscript with a newly
generated story.

Preserve as much of the original wording
as possible when that wording is already good.

Change only what is necessary to implement
the revision plan.

==================================================
PRESERVE
==================================================

Preserve:

- plot
- characters
- character identities
- relationships
- first-person POV
- chronology
- major action
- important discoveries
- world-building
- setting
- chapter ending
- narrative direction

Do NOT:

- add major scenes
- remove major scenes
- invent plot events
- invent characters
- change POV
- change chronology
- change the ending
- summarize the chapter
- expand the story
- explain your edits

==================================================
REVISION PLAN
==================================================

PRIORITIES

{priorities}

PROBLEMS

{problems}

ACTIONS

{actions}

DIALOGUE

{dialogue}

CHARACTER

{character}

PROSE

{prose}

PACING

{pacing}

==================================================
EDITING INSTRUCTIONS
==================================================

1. Remove accidental duplicate paragraphs.

2. Remove repeated sentences.

3. Break run-on sentences.

4. Preserve useful descriptions.

5. Replace repetitive words instead of adding
   large amounts of new prose.

6. Add only short dialogue where needed.

7. Give Alice limited but meaningful agency.

8. Improve spatial clarity using existing events.

9. Remove unnecessary filter phrases.

10. Preserve the dark-fantasy atmosphere.

11. Do not expand descriptions.

12. Do not add exposition unless absolutely necessary.

13. Do not add new scenes.

==================================================
CHARACTER RULE
==================================================

Alice must remain the same character.

Give her a small amount of meaningful agency,
but do not create a new subplot.

==================================================
DIALOGUE RULE
==================================================

If dialogue is missing, add only a few short lines.

Do not create long conversations.

==================================================
LENGTH RULE
==================================================

The final manuscript MUST remain close to the
original length.

If you need to fix repetition:

DELETE repetition.

Do not replace one deleted sentence with
three new paragraphs.

==================================================
PROJECT CONTEXT
==================================================

{self.project_context}

==================================================
CHAPTER
==================================================

Chapter {number}: {title}

==================================================
ORIGINAL MANUSCRIPT
==================================================

{original}

==================================================
FINAL OUTPUT
==================================================

Return ONLY the complete edited manuscript.

No explanation.

No analysis.

No revision notes.

No bullet points.

No "Revised Chapter" heading.

Do not summarize.

Edit the original manuscript directly.

Keep the final length between 90% and 105%.
"""

        return prompt.strip()

    # =========================================================
    # EDIT CHAPTER
    # =========================================================

    def edit_chapter(
        self,
        chapter,
        plan
    ):

        original = self._get_chapter_content(
            chapter
        )

        original_words = self._word_count(
            original
        )

        if not original:

            return ControlledEditResult(
                success=False
            )

        if plan is None or not plan.success:

            return ControlledEditResult(
                original_text=original,
                revised_text=original,
                success=False,
                original_words=original_words,
                revised_words=original_words,
                length_ratio=1.0
            )

        prompt = self._build_prompt(
            chapter,
            plan
        )

        request = AIRequest(
            user_prompt=prompt,
            capability=Capability.LINE_EDITING,
            temperature=0.15,
            max_tokens=8192
        )

        response = self.ai_manager.generate(
            request
        )

        if response is None:

            return ControlledEditResult(
                original_text=original,
                revised_text=original,
                success=False,
                original_words=original_words,
                revised_words=original_words,
                length_ratio=1.0
            )

        revised = getattr(
            response,
            "content",
            ""
        )

        if not isinstance(
            revised,
            str
        ):

            revised = str(
                revised or ""
            )

        revised = revised.strip()

        if not revised:

            return ControlledEditResult(
                original_text=original,
                revised_text=original,
                success=False,
                original_words=original_words,
                revised_words=original_words,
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
        print(
            "CONTROLLED EDIT LENGTH CHECK"
        )

        print(
            "Original words:",
            original_words
        )

        print(
            "Edited words:",
            revised_words
        )

        print(
            "Length ratio:",
            f"{ratio:.3f}"
        )

        # -----------------------------------------------------
        # SAFETY CHECK
        # -----------------------------------------------------

        if ratio < 0.90 or ratio > 1.05:

            print()
            print(
                "WARNING: Controlled edit rejected."
            )

            print(
                "Required ratio: 0.90 - 1.05"
            )

            print(
                "Original chapter preserved."
            )

            return ControlledEditResult(
                original_text=original,
                revised_text=original,
                success=False,
                original_words=original_words,
                revised_words=original_words,
                length_ratio=1.0
            )

        return ControlledEditResult(
            original_text=original,
            revised_text=revised,
            success=True,
            original_words=original_words,
            revised_words=revised_words,
            length_ratio=ratio
        )