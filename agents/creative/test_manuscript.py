from manuscript.manuscript import Manuscript
from manuscript.exporter import ManuscriptExporter


print()
print("========================================")
print("ELIRA MANUSCRIPT ENGINE TEST")
print("========================================")


manuscript = Manuscript(
    title="ELIRA Novel",
    author="Vyankatesh Nilesh Kale",
    genre="Dark Fantasy"
)


chapter_content = """
I stumbled through the crumbling archway,
my boots scraping against broken stone as
the weight of the tower above groaned and
shifted.

Alice's hand remained locked in mine.

Somewhere beneath us, something ancient
began to wake.
""".strip()


manuscript.add_chapter(
    number=5,
    title="Chapter 5",
    content=chapter_content
)


print()
print("Title:", manuscript.title)
print("Author:", manuscript.author)
print("Genre:", manuscript.genre)
print("Chapters:", manuscript.chapter_count())
print("Words:", manuscript.word_count())


exporter = ManuscriptExporter()


files = exporter.export_all(
    manuscript
)


print()
print("========================================")
print("MANUSCRIPT EXPORTED")
print("========================================")


for file_type, path in files.items():

    print(
        f"{file_type.upper():10} -> {path}"
    )


print()
print("========================================")
print("TEST COMPLETE")
print("========================================")