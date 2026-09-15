from dataclasses import dataclass


@dataclass
class ManuscriptStyle:

    font_name: str = "Times New Roman"

    font_size: int = 12

    chapter_title_size: int = 16

    title_size: int = 24

    line_spacing: float = 1.5

    paragraph_spacing: int = 12

    page_margin: float = 1.0