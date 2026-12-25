from pathlib import Path
import json

from writing.revise_chapter import load_chapter
from writing.chapter_revision import ChapterRevisionEngine


BASE_DIR = Path(__file__).resolve().parent.parent
CHAPTERS_FILE = BASE_DIR / "data" / "chapters.json"
OUTPUT_DIR = BASE_DIR / "output" / "revisions"


def load_database():
    return json.loads(
        CHAPTERS_FILE.read_text(
            encoding="utf-8"
        )
    )


def main():

    print()
    print("=" * 70)
    print("ELIRA MULTI-CHAPTER REVISION PIPELINE")
    print("=" * 70)

    if not CHAPTERS_FILE.exists():

        print()
        print(
            "ERROR: chapters.json not found:"
        )
        print(CHAPTERS_FILE)
        return

    chapters = load_database()

    if not chapters:

        print()
        print("ERROR: No chapters found.")
        return

    print()
    print(
        "Chapters found:",
        len(chapters)
    )

    print()

    engine = ChapterRevisionEngine()

    results = []

    for key in sorted(
        chapters.keys(),
        key=lambda x: int(x)
    ):

        chapter = chapters[key]

        number = chapter.get(
            "number",
            int(key)
        )

        title = chapter.get(
            "title",
            f"Chapter {number}"
        )

        draft = (
            chapter.get(
                "draft",
                ""
            )
            .strip()
        )

        print()
        print("=" * 70)
        print(
            f"PROCESSING CHAPTER {number}: {title}"
        )
        print("=" * 70)

        if not draft:

            print(
                "SKIPPED: Chapter has no draft."
            )

            results.append(
                (
                    number,
                    title,
                    "SKIPPED"
                )
            )

            continue

        source_file = (
            OUTPUT_DIR
            / f"Chapter_{number}_{title}_SOURCE.txt"
        )

        output_file = (
            OUTPUT_DIR
            / f"Chapter_{number}_FINAL_VERIFIED.txt"
        )

        OUTPUT_DIR.mkdir(
            parents=True,
            exist_ok=True
        )

        source_file.write_text(
            draft,
            encoding="utf-8"
        )

        print()
        print(
            "Source:",
            source_file
        )

        print(
            "Output:",
            output_file
        )

        try:

            engine.run(
                source_file,
                output_file
            )

            if output_file.exists():

                final_text = (
                    output_file.read_text(
                        encoding="utf-8"
                    )
                )

                final_words = len(
                    final_text.split()
                )

                print()
                print(
                    f"Chapter {number} completed."
                )

                print(
                    "Final words:",
                    final_words
                )

                results.append(
                    (
                        number,
                        title,
                        "SUCCESS"
                    )
                )

            else:

                print(
                    "FAILED: Output file not created."
                )

                results.append(
                    (
                        number,
                        title,
                        "FAILED"
                    )
                )

        except Exception as error:

            print()
            print(
                f"FAILED Chapter {number}:"
            )
            print(error)

            results.append(
                (
                    number,
                    title,
                    "FAILED"
                )
            )

    print()
    print("=" * 70)
    print("MULTI-CHAPTER REVISION SUMMARY")
    print("=" * 70)

    print()

    for number, title, status in results:

        print(
            f"Chapter {number} | "
            f"{title} | "
            f"{status}"
        )

    successful = sum(
        1
        for _, _, status in results
        if status == "SUCCESS"
    )

    failed = sum(
        1
        for _, _, status in results
        if status == "FAILED"
    )

    skipped = sum(
        1
        for _, _, status in results
        if status == "SKIPPED"
    )

    print()
    print(
        "Successful:",
        successful
    )

    print(
        "Failed:",
        failed
    )

    print(
        "Skipped:",
        skipped
    )

    print()

    if failed == 0:

        print(
            "STATUS: ALL AVAILABLE CHAPTERS PROCESSED"
        )

    else:

        print(
            "STATUS: SOME CHAPTERS FAILED"
        )

    print("=" * 70)


if __name__ == "__main__":
    main()