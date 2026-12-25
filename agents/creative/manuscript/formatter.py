from manuscript.manuscript import Manuscript
from manuscript.styles import ManuscriptStyle


class ManuscriptFormatter:

    def __init__(
        self,
        style: ManuscriptStyle = None
    ):

        self.style = (
            style
            if style is not None
            else ManuscriptStyle()
        )

    def format_markdown(
        self,
        manuscript: Manuscript
    ) -> str:

        lines = []

        lines.append(
            f"# {manuscript.title}"
        )

        lines.append("")

        if manuscript.author:

            lines.append(
                f"**Author:** {manuscript.author}"
            )

            lines.append("")

        if manuscript.genre:

            lines.append(
                f"**Genre:** {manuscript.genre}"
            )

            lines.append("")

        lines.append("---")

        lines.append("")

        for chapter in manuscript.chapters:

            lines.append(
                f"## {chapter.title}"
            )

            lines.append("")

            paragraphs = chapter.content.split(
                "\n"
            )

            for paragraph in paragraphs:

                paragraph = paragraph.strip()

                if paragraph:

                    lines.append(paragraph)
                    lines.append("")

            lines.append("---")
            lines.append("")

        return "\n".join(lines).strip()

    def format_plain_text(
        self,
        manuscript: Manuscript
    ) -> str:

        lines = []

        lines.append(
            manuscript.title.upper()
        )

        lines.append("")

        if manuscript.author:

            lines.append(
                f"Author: {manuscript.author}"
            )

            lines.append("")

        for chapter in manuscript.chapters:

            lines.append(
                chapter.title.upper()
            )

            lines.append("")

            lines.append(
                chapter.content.strip()
            )

            lines.append("")

        return "\n".join(lines).strip()