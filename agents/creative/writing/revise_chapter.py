import json
import sys
from pathlib import Path

from writing.chapter_revision import ChapterRevisionEngine


BASE_DIR = Path(__file__).resolve().parent.parent
CHAPTERS_FILE = BASE_DIR / "data" / "chapters.json"
OUTPUT_DIR = BASE_DIR / "output" / "revisions"


def load_chapter(chapter_number):
    if not CHAPTERS_FILE.exists():
        raise FileNotFoundError(
            f"Chapter database not found: {CHAPTERS_FILE}"
        )

    data = json.loads(
        CHAPTERS_FILE.read_text(
            encoding="utf-8"
        )
    )

    key = str(chapter_number)

    if key not in data:
        available = ", ".join(
            sorted(data.keys(), key=lambda x: int(x))
        )

        raise ValueError(
            f"Chapter {chapter_number} does not exist in "
            f"{CHAPTERS_FILE.name}.\n"
            f"Available chapters: {available}"
        )

    chapter = data[key]

    draft = chapter.get("draft", "").strip()

    if not draft:
        raise ValueError(
            f"Chapter {chapter_number} has no draft."
        )

    title = chapter.get(
        "title",
        f"Chapter_{chapter_number}"
    )

    return title, draft


def create_source_file(
    chapter_number,
    title,
    draft
):
    safe_title = "".join(
        c if c.isalnum() or c in " _-" else "_"
        for c in title
    ).strip()

    source_file = (
        OUTPUT_DIR
        / f"Chapter_{chapter_number}_{safe_title}_SOURCE.txt"
    )

    source_file.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    source_file.write_text(
        draft,
        encoding="utf-8"
    )

    return source_file


def main():

    if len(sys.argv) != 2:

        print()
        print("=" * 60)
        print("ELIRA CHAPTER REVISION COMMAND")
        print("=" * 60)
        print()
        print(
            "Usage:"
        )
        print(
            "python -m writing.revise_chapter <chapter_number>"
        )
        print()
        print(
            "Example:"
        )
        print(
            "python -m writing.revise_chapter 5"
        )
        print()

        return

    chapter_number = sys.argv[1]

    try:
        chapter_number = int(
            chapter_number
        )
    except ValueError:

        print(
            f"ERROR: Invalid chapter number: "
            f"{chapter_number}"
        )

        return

    print()
    print("=" * 60)
    print("ELIRA AUTOMATIC CHAPTER REVISION")
    print("=" * 60)

    try:

        title, draft = load_chapter(
            chapter_number
        )

        source_file = create_source_file(
            chapter_number,
            title,
            draft
        )

        output_file = (
            OUTPUT_DIR
            / f"Chapter_{chapter_number}_FINAL_VERIFIED.txt"
        )

        print()
        print("CHAPTER")
        print("-" * 60)
        print(
            f"Chapter: {chapter_number}"
        )
        print(
            f"Title: {title}"
        )
        print(
            f"Source: {source_file}"
        )
        print(
            f"Output: {output_file}"
        )

        print()
        print(
            "Source paragraphs:",
            len(
                [
                    p
                    for p in draft.split("\n\n")
                    if p.strip()
                ]
            )
        )

        print(
            "Source words:",
            len(draft.split())
        )

        print()
        print(
            "Starting revision engine..."
        )

        engine = ChapterRevisionEngine()

        engine.run(
            source_file,
            output_file
        )

        if not output_file.exists():

            raise RuntimeError(
                "Revision engine completed but "
                "output file was not created."
            )

        final_text = output_file.read_text(
            encoding="utf-8"
        )

        paragraphs = [
            p
            for p in final_text.split("\n\n")
            if p.strip()
        ]

        print()
        print("=" * 60)
        print("AUTOMATIC REVISION COMPLETE")
        print("=" * 60)
        print()
        print(
            "Chapter:",
            chapter_number
        )
        print(
            "Title:",
            title
        )
        print(
            "Final paragraphs:",
            len(paragraphs)
        )
        print(
            "Final words:",
            len(final_text.split())
        )
        print(
            "Final file:",
            output_file
        )
        print()
        print(
            "STATUS: SUCCESS"
        )
        print("=" * 60)

    except Exception as error:

        print()
        print("=" * 60)
        print("REVISION FAILED")
        print("=" * 60)
        print()
        print(
            "ERROR:",
            error
        )
        print()
        print("=" * 60)


if __name__ == "__main__":
    main()