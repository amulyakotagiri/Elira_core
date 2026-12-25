from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt

from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak
)

from manuscript.manuscript import Manuscript
from manuscript.formatter import ManuscriptFormatter


class ManuscriptExporter:

    def __init__(
        self,
        output_directory: str = "output/manuscript"
    ):

        self.output_directory = Path(
            output_directory
        )

        self.output_directory.mkdir(
            parents=True,
            exist_ok=True
        )

        self.formatter = ManuscriptFormatter()

    # ==========================================
    # MARKDOWN
    # ==========================================

    def export_markdown(
        self,
        manuscript: Manuscript
    ) -> Path:

        path = (
            self.output_directory
            / f"{(manuscript.title or '').strip() or 'manuscript'}.md"
        )

        content = (
            self.formatter.format_markdown(
                manuscript
            )
        )

        path.write_text(
            content,
            encoding="utf-8"
        )

        return path

    # ==========================================
    # PLAIN TEXT
    # ==========================================

    def export_text(
        self,
        manuscript: Manuscript
    ) -> Path:

        path = (
            self.output_directory
            / f"{(manuscript.title or '').strip() or 'manuscript'}.txt"
        )

        content = (
            self.formatter.format_plain_text(
                manuscript
            )
        )

        path.write_text(
            content,
            encoding="utf-8"
        )

        return path

    # ==========================================
    # DOCX
    # ==========================================

    def export_docx(
        self,
        manuscript: Manuscript
    ) -> Path:

        path = (
            self.output_directory
            / f"{(manuscript.title or '').strip() or 'manuscript'}.docx"
        )

        document = Document()

        section = document.sections[0]

        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)

        # --------------------------------------
        # DEFAULT FONT
        # --------------------------------------

        normal_style = document.styles["Normal"]

        normal_style.font.name = (
            "Times New Roman"
        )

        normal_style.font.size = Pt(12)

        # --------------------------------------
        # TITLE
        # --------------------------------------

        title = document.add_paragraph()

        title.alignment = (
            WD_ALIGN_PARAGRAPH.CENTER
        )

        run = title.add_run(
            manuscript.title
        )

        run.bold = True
        run.font.name = "Times New Roman"
        run.font.size = Pt(24)

        # --------------------------------------
        # AUTHOR
        # --------------------------------------

        if manuscript.author:

            author = document.add_paragraph()

            author.alignment = (
                WD_ALIGN_PARAGRAPH.CENTER
            )

            run = author.add_run(
                manuscript.author
            )

            run.font.name = "Times New Roman"
            run.font.size = Pt(12)

        # --------------------------------------
        # GENRE
        # --------------------------------------

        if manuscript.genre:

            genre = document.add_paragraph()

            genre.alignment = (
                WD_ALIGN_PARAGRAPH.CENTER
            )

            run = genre.add_run(
                manuscript.genre
            )

            run.italic = True
            run.font.name = "Times New Roman"
            run.font.size = Pt(12)

        document.add_page_break()

        # --------------------------------------
        # CHAPTERS
        # --------------------------------------

        for index, chapter in enumerate(
            manuscript.chapters
        ):

            chapter_title = (
                document.add_paragraph()
            )

            chapter_title.alignment = (
                WD_ALIGN_PARAGRAPH.CENTER
            )

            run = chapter_title.add_run(
                chapter.title
            )

            run.bold = True
            run.font.name = "Times New Roman"
            run.font.size = Pt(16)

            for paragraph_text in (
                chapter.content.split("\n")
            ):

                paragraph_text = (
                    paragraph_text.strip()
                )

                if not paragraph_text:
                    continue

                paragraph = (
                    document.add_paragraph()
                )

                paragraph.paragraph_format.line_spacing = (
                    1.5
                )

                paragraph.paragraph_format.space_after = (
                    Pt(12)
                )

                run = paragraph.add_run(
                    paragraph_text
                )

                run.font.name = (
                    "Times New Roman"
                )

                run.font.size = Pt(12)

            if index < len(
                manuscript.chapters
            ) - 1:

                document.add_page_break()

        document.save(path)

        return path

    # ==========================================
    # PDF
    # ==========================================

    def export_pdf(
        self,
        manuscript: Manuscript
    ) -> Path:

        path = (
            self.output_directory
            / f"{(manuscript.title or '').strip() or 'manuscript'}.pdf"
        )

        document = SimpleDocTemplate(
            str(path),
            pagesize=LETTER,
            rightMargin=inch,
            leftMargin=inch,
            topMargin=inch,
            bottomMargin=inch
        )

        styles = getSampleStyleSheet()

        title_style = styles["Title"]

        chapter_style = styles["Heading1"]

        body_style = styles["BodyText"]

        body_style.fontName = (
            "Times-Roman"
        )

        body_style.fontSize = 12

        body_style.leading = 18

        story = []

        # --------------------------------------
        # TITLE
        # --------------------------------------

        if (manuscript.title or "").strip() or manuscript.author or manuscript.genre:
            if (manuscript.title or "").strip():
                story.append(
                    Paragraph(
                        html.escape(manuscript.title),
                        title_style
                    )
                )
                story.append(Spacer(1, 20))

            if manuscript.author:
                story.append(
                    Paragraph(
                        html.escape(manuscript.author),
                        body_style
                    )
                )
                story.append(Spacer(1, 10))

            if manuscript.genre:
                story.append(
                    Paragraph(
                        html.escape(manuscript.genre),
                        body_style
                    )
                )

            story.append(PageBreak())

        # --------------------------------------
        # CHAPTERS
        # --------------------------------------

        for index, chapter in enumerate(
            manuscript.chapters
        ):

            story.append(
                Paragraph(
                    chapter.title,
                    chapter_style
                )
            )

            story.append(
                Spacer(1, 12)
            )

            paragraphs = (
                chapter.content.split("\n")
            )

            for paragraph_text in paragraphs:

                paragraph_text = (
                    paragraph_text.strip()
                )

                if not paragraph_text:
                    continue

                story.append(
                    Paragraph(
                        paragraph_text,
                        body_style
                    )
                )

                story.append(
                    Spacer(1, 8)
                )

            if index < len(
                manuscript.chapters
            ) - 1:

                story.append(
                    PageBreak()
                )

        document.build(story)

        return path

    # ==========================================
    # EXPORT EVERYTHING
    # ==========================================

    def export_all(
        self,
        manuscript: Manuscript
    ) -> dict:

        return {
            "markdown": self.export_markdown(
                manuscript
            ),

            "text": self.export_text(
                manuscript
            ),

            "docx": self.export_docx(
                manuscript
            ),

            "pdf": self.export_pdf(
                manuscript
            )
        }