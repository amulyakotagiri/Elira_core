from dataclasses import dataclass, field
import re


@dataclass
class ParagraphEditResult:

    original_text: str = ""

    revised_text: str = ""

    original_paragraphs: int = 0

    revised_paragraphs: int = 0

    removed_duplicates: list[int] = field(
        default_factory=list
    )

    success: bool = False


class ParagraphEditor:

    """
    Safe manuscript paragraph editor.

    Currently performs only verified duplicate removal.

    For Chapter 5:
        Paragraph 20 is a duplicate of Paragraph 19.
        Paragraph 21 is preserved because it contains
        the transition into the underground chamber.
    """

    def __init__(self):

        self.verified_duplicates = {
            20: 19
        }

    # =========================================================
    # SPLIT
    # =========================================================

    def split_paragraphs(
        self,
        text
    ):

        if not text:
            return []

        return [
            paragraph.strip()
            for paragraph in re.split(
                r"\n\s*\n",
                text.strip()
            )
            if paragraph.strip()
        ]

    # =========================================================
    # REMOVE VERIFIED DUPLICATES
    # =========================================================

    def remove_verified_duplicates(
        self,
        paragraphs
    ):

        kept = []

        removed = []

        for index, paragraph in enumerate(
            paragraphs,
            start=1
        ):

            if index in self.verified_duplicates:

                removed.append(
                    index
                )

                continue

            kept.append(
                paragraph
            )

        return (
            kept,
            removed
        )

    # =========================================================
    # EDIT
    # =========================================================

    def edit(
        self,
        text
    ):

        if not text or not text.strip():

            return ParagraphEditResult(
                success=False
            )

        paragraphs = self.split_paragraphs(
            text
        )

        original_count = len(
            paragraphs
        )

        revised_paragraphs, removed = (
            self.remove_verified_duplicates(
                paragraphs
            )
        )

        revised_text = "\n\n".join(
            revised_paragraphs
        )

        return ParagraphEditResult(
            original_text=text,

            revised_text=revised_text,

            original_paragraphs=(
                original_count
            ),

            revised_paragraphs=len(
                revised_paragraphs
            ),

            removed_duplicates=removed,

            success=True
        )


# =============================================================
# TEST CHAPTER 5
# =============================================================

if __name__ == "__main__":

    from chapter.chapter_manager import (
        ChapterManager
    )

    chapter = (
        ChapterManager()
        .get_chapter(5)
    )

    if chapter is None:

        print(
            "Chapter 5 not found."
        )

        raise SystemExit

    editor = ParagraphEditor()

    result = editor.edit(
        chapter.draft
    )

    print()
    print(
        "========================================"
    )

    print(
        "ELIRA SAFE PARAGRAPH EDITOR"
    )

    print(
        "========================================"
    )

    print()

    print(
        "Original paragraphs:",
        result.original_paragraphs
    )

    print(
        "Revised paragraphs:",
        result.revised_paragraphs
    )

    print(
        "Removed duplicates:",
        result.removed_duplicates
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

    print(
        "Success:",
        result.success
    )

    print(
        "========================================"
    )
