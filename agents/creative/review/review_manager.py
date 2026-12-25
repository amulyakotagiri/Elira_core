from pathlib import Path


class ReviewManager:
    """
    Manages human review of AI-generated revisions.

    ELIRA never automatically replaces the author's
    original manuscript.
    """

    def __init__(
        self,
        revision_directory="output/revisions"
    ):
        self.revision_directory = Path(
            revision_directory
        )

    # =========================================================
    # LOAD ORIGINAL
    # =========================================================

    def load_original(
        self,
        chapter_number: int
    ) -> str:

        path = (
            self.revision_directory
            / f"Chapter_{chapter_number}_Original.md"
        )

        if not path.exists():
            return ""

        return path.read_text(
            encoding="utf-8"
        )

    # =========================================================
    # LOAD REVISED
    # =========================================================

    def load_revised(
        self,
        chapter_number: int
    ) -> str:

        path = (
            self.revision_directory
            / f"Chapter_{chapter_number}_Revised.md"
        )

        if not path.exists():
            return ""

        return path.read_text(
            encoding="utf-8"
        )

    # =========================================================
    # SAVE AS NEW DRAFT
    # =========================================================

    def save_as_new_draft(
        self,
        chapter_number: int,
        revised_text: str
    ) -> Path:

        path = (
            self.revision_directory
            / f"Chapter_{chapter_number}_Accepted_Revision.md"
        )

        path.write_text(
            revised_text,
            encoding="utf-8"
        )

        return path

    # =========================================================
    # REVIEW SUMMARY
    # =========================================================

    def review_summary(
        self,
        chapter_number: int
    ) -> dict:

        original = self.load_original(
            chapter_number
        )

        revised = self.load_revised(
            chapter_number
        )

        return {
            "chapter": chapter_number,
            "original_available": bool(
                original
            ),
            "revision_available": bool(
                revised
            ),
            "original_characters": len(
                original
            ),
            "revision_characters": len(
                revised
            )
        }