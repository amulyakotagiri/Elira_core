from pathlib import Path


class RevisionExporter:
    """
    Saves AI-generated revisions separately from
    the original manuscript.
    """

    def __init__(
        self,
        output_directory: str = "output/revisions"
    ):
        self.output_directory = Path(
            output_directory
        )

        self.output_directory.mkdir(
            parents=True,
            exist_ok=True
        )

    # =========================================================
    # SAVE ORIGINAL
    # =========================================================

    def save_original(
        self,
        chapter,
        text: str
    ) -> Path:

        path = (
            self.output_directory
            / f"Chapter_{chapter.number}_Original.md"
        )

        content = f"""# {chapter.title}

## Original Manuscript

{text}
"""

        path.write_text(
            content,
            encoding="utf-8"
        )

        return path

    # =========================================================
    # SAVE REVISED
    # =========================================================

    def save_revised(
        self,
        chapter,
        text: str
    ) -> Path:

        path = (
            self.output_directory
            / f"Chapter_{chapter.number}_Revised.md"
        )

        content = f"""# {chapter.title}

## AI Suggested Revision

{text}
"""

        path.write_text(
            content,
            encoding="utf-8"
        )

        return path

    # =========================================================
    # SAVE REVISION REPORT
    # =========================================================

    def save_report(
        self,
        chapter,
        critique,
        revised_text: str
    ) -> Path:

        path = (
            self.output_directory
            / f"Chapter_{chapter.number}_Revision_Report.md"
        )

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

        content = f"""# Chapter {chapter.number} Revision Report

## Chapter

**Title:** {chapter.title}

**Original Word Count:** {chapter.word_count}

**Critique Score:** {critique.overall_score} / 10

---

## Strengths

{strengths}

---

## Weaknesses

{weaknesses}

---

## Pacing

{critique.pacing}

---

## Character

{critique.character}

---

## Dialogue

{critique.dialogue}

---

## Prose

{critique.prose}

---

## World-Building

{critique.world_building}

---

## Consistency

{critique.consistency}

---

## Actionable Suggestions

{suggestions}

---

## Author Growth

{critique.author_growth}

---

## AI Suggested Revision

{revised_text}
"""

        path.write_text(
            content,
            encoding="utf-8"
        )

        return path