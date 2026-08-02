import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from schemas.chapter import Chapter


class ChapterManager:
    """
    Manages chapters in a creative project.
    """

    def __init__(self):
        self.chapters = {}

    def create_chapter(self, number, title):

        if number in self.chapters:
            print(f"Chapter {number} already exists.")
            return self.chapters[number]

        chapter = Chapter(number=number, title=title)

        self.chapters[number] = chapter

        return chapter

    def get_chapter(self, number):
        return self.chapters.get(number)

    def list_chapters(self):
        return list(self.chapters.keys())

    def delete_chapter(self, number):

        if number in self.chapters:
            del self.chapters[number]