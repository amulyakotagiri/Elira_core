from pathlib import Path
import difflib


FINAL_FILE = Path(
    "output/revisions/Chapter_5_The_Escape_FINAL.txt"
)

SMART_FILE = Path(
    "output/revisions/Chapter_5_The_Escape_SMART_TEST.txt"
)

OUTPUT_FILE = Path(
    "output/revisions/Chapter_5_SMART_COMPARISON.txt"
)


def load_paragraphs(path):
    text = path.read_text(encoding="utf-8")
    return [
        p.strip()
        for p in text.split("\n\n")
        if p.strip()
    ]


def main():

    print("=" * 70)
    print("ELIRA CHAPTER 5 SMART REVISION COMPARISON")
    print("=" * 70)

    if not FINAL_FILE.exists():
        print("ERROR: FINAL chapter not found.")
        return

    if not SMART_FILE.exists():
        print("ERROR: SMART revision not found.")
        return

    final_paragraphs = load_paragraphs(FINAL_FILE)
    smart_paragraphs = load_paragraphs(SMART_FILE)

    if len(final_paragraphs) != len(smart_paragraphs):
        print("ERROR: Paragraph counts do not match.")
        print("FINAL:", len(final_paragraphs))
        print("SMART:", len(smart_paragraphs))
        return

    output = []

    output.append("=" * 70)
    output.append("ELIRA CHAPTER 5 - SMART REVISION CONTENT REVIEW")
    output.append("=" * 70)
    output.append("")

    changed_count = 0

    for index, (original, revised) in enumerate(
        zip(final_paragraphs, smart_paragraphs),
        start=1
    ):

        if original == revised:
            continue

        changed_count += 1

        output.append("")
        output.append("=" * 70)
        output.append(f"PARAGRAPH {index}")
        output.append("=" * 70)

        output.append("")
        output.append(
            f"Original words: {len(original.split())}"
        )

        output.append(
            f"SMART words:    {len(revised.split())}"
        )

        output.append(
            f"Difference:     {len(revised.split()) - len(original.split())}"
        )

        output.append("")
        output.append("ORIGINAL")
        output.append("-" * 70)
        output.append(original)

        output.append("")
        output.append("SMART REVISION")
        output.append("-" * 70)
        output.append(revised)

        output.append("")
        output.append("WORD-LEVEL DIFF")
        output.append("-" * 70)

        diff = difflib.ndiff(
            original.split(),
            revised.split()
        )

        diff_lines = []

        for line in diff:

            if line.startswith("- "):
                diff_lines.append(
                    "REMOVED: " + line[2:]
                )

            elif line.startswith("+ "):
                diff_lines.append(
                    "ADDED:   " + line[2:]
                )

        if diff_lines:
            output.extend(diff_lines)
        else:
            output.append("No word-level differences detected.")

    output.append("")
    output.append("=" * 70)
    output.append("SUMMARY")
    output.append("=" * 70)
    output.append("")
    output.append(
        f"FINAL paragraphs: {len(final_paragraphs)}"
    )
    output.append(
        f"SMART paragraphs: {len(smart_paragraphs)}"
    )
    output.append(
        f"Changed paragraphs: {changed_count}"
    )
    output.append("")
    output.append(
        "Original FINAL file was NOT modified."
    )
    output.append(
        "SMART_TEST file was NOT modified."
    )

    OUTPUT_FILE.write_text(
        "\n".join(output),
        encoding="utf-8"
    )

    print()
    print("Comparison created successfully.")
    print()
    print("Changed paragraphs:", changed_count)
    print()
    print("Comparison file:")
    print(OUTPUT_FILE)
    print()
    print("=" * 70)


if __name__ == "__main__":
    main()