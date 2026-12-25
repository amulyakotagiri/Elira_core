from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class ManuscriptChapter:
    number: int
    title: str
    content: str


@dataclass
class Manuscript:
    title: str
    author: str
    genre: str = ""
    chapters: List[ManuscriptChapter] = field(
        default_factory=list
    )

    def add_chapter(
        self,
        number: int,
        content: str,
        title: Optional[str] = None
    ) -> None:

        if title is None:
            title = f"Chapter {number}"

        chapter = ManuscriptChapter(
            number=number,
            title=title,
            content=content.strip()
        )

        self.chapters.append(chapter)

        self.chapters.sort(
            key=lambda chapter: chapter.number
        )

    def get_chapter(
        self,
        number: int
    ) -> Optional[ManuscriptChapter]:

        for chapter in self.chapters:

            if chapter.number == number:
                return chapter

        return None

    def chapter_count(self) -> int:
        return len(self.chapters)

    def word_count(self) -> int:

        total = 0

        for chapter in self.chapters:

            total += len(
                chapter.content.split()
            )

        return total

    def full_text(self) -> str:

        sections = []

        for chapter in self.chapters:

            sections.append(
                f"{chapter.title}\n\n"
                f"{chapter.content}"
            )

        return "\n\n".join(sections)