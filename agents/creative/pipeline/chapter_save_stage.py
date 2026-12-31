from manuscript.manuscript import Manuscript
from manuscript.exporter import ManuscriptExporter


class ChapterSaveStage:
    """
    Saves successful AI-generated chapter content
    and exports the manuscript.

    If the requested chapter does not exist,
    it is automatically created before saving.
    """

    def __init__(
        self,
        chapter_manager,
        memory_manager,
        manuscript=None
    ):
        self.chapter_manager = chapter_manager
        self.memory_manager = memory_manager
        self.manuscript = manuscript

        self.exporter = ManuscriptExporter()

    STORY_KEYWORDS = {
        "chapter", "novel", "continue", "scene", "story", "silas",
        "vault", "archivist", "protagonist", "plot", "manuscript",
    }

    def _is_story_request(self, text: str) -> bool:
        lower = (text or "").lower()
        return any(kw in lower for kw in self.STORY_KEYWORDS)

    def run(self, pipeline_context):
        if not self._is_story_request(getattr(pipeline_context, "user_request", "")):
            print("? Standalone mode ? skipped chapter save & manuscript export.")
            return pipeline_context


        response = pipeline_context.response

        # --------------------------------------------------
        # CHECK AI RESPONSE
        # --------------------------------------------------

        if response is None:

            print(
                "âš  No AI response. "
                "Chapter was not saved."
            )

            return pipeline_context

        if not response.success:

            print(
                "âš  AI generation failed. "
                "Chapter was not saved."
            )

            print(
                "Reason:",
                response.error
            )

            return pipeline_context

        content = response.content

        if not content or not content.strip():

            print(
                "âš  AI returned empty content. "
                "Chapter was not saved."
            )

            return pipeline_context

        # --------------------------------------------------
        # CURRENT CHAPTER
        # --------------------------------------------------

        chapter_number = (
            pipeline_context.project_context.chapter
        )

        if not chapter_number:

            print(
                "âš  No chapter number found. "
                "Chapter was not saved."
            )

            return pipeline_context

        # --------------------------------------------------
        # MAKE SURE CHAPTER EXISTS
        # --------------------------------------------------

        chapter = self.chapter_manager.get_chapter(
            chapter_number
        )

        if chapter is None:

            print(
                f"Chapter {chapter_number} does not exist."
            )

            print(
                f"âœ“ Creating Chapter {chapter_number}."
            )

            chapter = self.chapter_manager.create_chapter(
                chapter_number,
                f"Chapter {chapter_number}"
            )

        # --------------------------------------------------
        # SAVE CHAPTER DRAFT
        # --------------------------------------------------

        chapter = self.chapter_manager.update_draft(
            chapter_number,
            content,
            append=True
        )

        # --------------------------------------------------
        # SAVE MEMORY
        # --------------------------------------------------

        self.memory_manager.update_chapter_memory(
            chapter_number,
            chapter.draft,
            project=pipeline_context.project
        )

        print(
            f"âœ“ Chapter {chapter_number} saved."
        )

        print(
            f"âœ“ Word count: {chapter.word_count}"
        )

        print(
            f"âœ“ Chapter {chapter_number} "
            f"stored in memory."
        )

        # ==================================================
        # MANUSCRIPT
        # ==================================================

        if self.manuscript is None:

            print(
                "âš  Manuscript not configured."
            )

            return pipeline_context

        try:

            project_context = (
                pipeline_context.project_context
            )

            # --------------------------------------------------
            # UPDATE METADATA
            # --------------------------------------------------

            self.manuscript.title = (
                project_context.project
            )

            self.manuscript.genre = (
                project_context.genre
            )

            # --------------------------------------------------
            # FIND EXISTING CHAPTER
            # --------------------------------------------------

            existing = (
                self.manuscript.get_chapter(
                    chapter_number
                )
            )

            if existing:

                existing.content = (
                    chapter.draft.strip()
                )

                # Preserve the existing title.
                # Only use the default title if necessary.
                if not existing.title:

                    existing.title = (
                        chapter.title
                    )

            else:

                self.manuscript.add_chapter(
                    chapter_number,
                    chapter.draft,
                    chapter.title or
                    f"Chapter {chapter_number}"
                )

            # --------------------------------------------------
            # EXPORT ALL FORMATS
            # --------------------------------------------------

            files = self.exporter.export_all(
                self.manuscript
            )

            print()
            print(
                "âœ“ MANUSCRIPT EXPORTED"
            )

            print(
                f"MARKDOWN -> {files['markdown']}"
            )

            print(
                f"TEXT     -> {files['text']}"
            )

            print(
                f"DOCX     -> {files['docx']}"
            )

            print(
                f"PDF      -> {files['pdf']}"
            )

        except Exception as error:

            print(
                "âš  Manuscript export failed:"
            )

            print(
                error
            )

        return pipeline_context