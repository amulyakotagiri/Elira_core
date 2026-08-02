from chapter.chapter_manager import ChapterManager

manager = ChapterManager()

chapter = manager.create_chapter(
    number=1,
    title="The Beginning"
)

chapter.characters.append("John")
chapter.characters.append("Alice")

chapter.locations.append("Lumina")

chapter.events.append("John meets Alice")

chapter.word_count = 4231

print(manager.list_chapters())

print(manager.get_chapter(1))