from pathlib import Path

from writing.writing_critic import WritingCritique


class CritiqueExporter:
    """
    Saves AI writing critiques as professional Markdown reports.
    """

    def __init__(
        self,
        output_directory="output/critiques"
    ):

        self.output_directory = Path(
            output_directory
        )

        self.output_directory.mkdir(
            parents=True,
            exist_ok=True
        )

    def export(
        self,
        chapter,
        critique: WritingCritique
    ) -> Path:

        safe_title = "".join(
            character
            if character.isalnum() or character in " _-"
            else "_"
            for character in chapter.title
        ).strip()

        filename = (
            f"Chapter_{chapter.number}_"
            f"{safe_title}_Critique.md"
        )

        path = (
            self.output_directory
            / filename
        )

        content = self._build_report(
            chapter,
            critique
        )

        path.write_text(
            content,
            encoding="utf-8"
        )

        return path

    def _build_report(
        self,
        chapter,
        critique: WritingCritique
    ) -> str:

        strengths = "\n".join(
            f"- {item}"
            for item in critique.strengths
        )

        weaknesses = "\n".join(
            f"- {item}"
            for item in critique.weaknesses
        )

        suggestions = "\n".join(
            f"- {item}"
            for item in critique.suggestions
        )

        return f"""# ELIRA â€” Chapter Critique

## Chapter Information

**Chapter:** {chapter.number}

**Title:** {chapter.title}

**Word Count:** {chapter.word_count}

---

# Overall Score

## {critique.overall_score} / 10

---

# Strengths

{strengths}

---

# Weaknesses

{weaknesses}

---

# Pacing

{critique.pacing}

---

# Character

{critique.character}

---

# Dialogue

{critique.dialogue}

---

# Prose

{critique.prose}

---

# World-Building

{critique.world_building}

---

# Consistency

{critique.consistency}

---

# Actionable Suggestions

{suggestions}

---

# Author Growth

{critique.author_growth}

---

## ELIRA Editorial Note

This critique is intended to help the author
identify patterns, improve craft, and develop
a stronger individual writing voice.

The manuscript itself has not been modified
by the critic.
"""
