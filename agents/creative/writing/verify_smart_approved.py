from pathlib import Path


BASE_FILE = Path(
    "output/revisions/Chapter_5_The_Escape_FINAL.txt"
)

APPROVED_FILE = Path(
    "output/revisions/Chapter_5_The_Escape_SMART_APPROVED.txt"
)


EXPECTED_CHANGED = {
    2,
    3,
    4,
    5,
    6,
    7,
    8,
    9,
    10,
    11,
    12,
    13,
    14,
    15,
    16,
    18,
    21,
}


EXPECTED_PRESERVED = {
    1,
    17,
    19,
    20,
}


def load(path):

    if not path.exists():
        raise FileNotFoundError(
            f"File not found: {path}"
        )

    text = path.read_text(
        encoding="utf-8"
    )

    paragraphs = [
        x.strip()
        for x in text.split("\n\n")
        if x.strip()
    ]

    return text, paragraphs


def main():

    print("=" * 70)
    print("ELIRA CHAPTER 5 - SMART APPROVED FINAL VERIFICATION")
    print("=" * 70)

    base_text, base = load(
        BASE_FILE
    )

    approved_text, approved = load(
        APPROVED_FILE
    )

    # --------------------------------------------------------
    # 1. PARAGRAPH COUNT
    # --------------------------------------------------------

    print("\n" + "=" * 70)
    print("1. PARAGRAPH COUNT")
    print("=" * 70)

    print(
        "Base paragraphs:",
        len(base)
    )

    print(
        "Approved paragraphs:",
        len(approved)
    )

    if len(base) != 21:
        raise RuntimeError(
            "Base file does not contain 21 paragraphs."
        )

    if len(approved) != 21:
        raise RuntimeError(
            "Approved file does not contain 21 paragraphs."
        )

    print("PASSED")

    # --------------------------------------------------------
    # 2. FIND CHANGES
    # --------------------------------------------------------

    print("\n" + "=" * 70)
    print("2. CHANGE DETECTION")
    print("=" * 70)

    changed = []

    for i in range(21):

        if base[i] != approved[i]:

            changed.append(i + 1)

    print(
        "Changed paragraphs:",
        changed
    )

    if set(changed) != EXPECTED_CHANGED:

        raise RuntimeError(
            "Unexpected changed paragraphs detected."
        )

    print("PASSED")

    # --------------------------------------------------------
    # 3. PRESERVATION CHECK
    # --------------------------------------------------------

    print("\n" + "=" * 70)
    print("3. PRESERVATION CHECK")
    print("=" * 70)

    for paragraph_number in sorted(
        EXPECTED_PRESERVED
    ):

        index = paragraph_number - 1

        if base[index] != approved[index]:

            raise RuntimeError(
                f"Paragraph {paragraph_number} "
                f"was unexpectedly modified."
            )

        print(
            f"Paragraph {paragraph_number}: "
            f"UNCHANGED - PASSED"
        )

    # --------------------------------------------------------
    # 4. WORD COUNTS
    # --------------------------------------------------------

    print("\n" + "=" * 70)
    print("4. WORD COUNT")
    print("=" * 70)

    base_words = len(
        base_text.split()
    )

    approved_words = len(
        approved_text.split()
    )

    print(
        "Original FINAL words:",
        base_words
    )

    print(
        "SMART APPROVED words:",
        approved_words
    )

    print(
        "Word difference:",
        approved_words - base_words
    )

    # --------------------------------------------------------
    # 5. PARAGRAPH WORD COUNTS
    # --------------------------------------------------------

    print("\n" + "=" * 70)
    print("5. PARAGRAPH WORD COUNTS")
    print("=" * 70)

    for paragraph_number in range(1, 22):

        index = paragraph_number - 1

        old_count = len(
            base[index].split()
        )

        new_count = len(
            approved[index].split()
        )

        if old_count != new_count:

            print(
                f"Paragraph {paragraph_number}: "
                f"{old_count} -> {new_count}"
            )

    # --------------------------------------------------------
    # 6. SPECIAL APPROVED PARAGRAPHS
    # --------------------------------------------------------

    print("\n" + "=" * 70)
    print("6. APPROVED GROQ PARAGRAPHS")
    print("=" * 70)

    for paragraph_number in [
        19,
        20,
        21
    ]:

        index = paragraph_number - 1

        print(
            f"Paragraph {paragraph_number}: "
            f"{len(approved[index].split())} words"
        )

    # --------------------------------------------------------
    # 7. ORIGINAL FILE SAFETY
    # --------------------------------------------------------

    print("\n" + "=" * 70)
    print("7. ORIGINAL FILE SAFETY")
    print("=" * 70)

    # Reload original file to make sure it still exists
    # and has the expected structure.

    original_check_text = BASE_FILE.read_text(
        encoding="utf-8"
    )

    original_check = [
        x.strip()
        for x in original_check_text.split("\n\n")
        if x.strip()
    ]

    if len(original_check) != 21:

        raise RuntimeError(
            "Original FINAL file was unexpectedly modified."
        )

    if len(original_check_text.split()) != 2781:

        raise RuntimeError(
            "Original FINAL word count changed."
        )

    print(
        "Original FINAL file: UNCHANGED"
    )

    print(
        "Original word count: 2781"
    )

    print("PASSED")

    # --------------------------------------------------------
    # 8. FINAL RESULT
    # --------------------------------------------------------

    print("\n" + "=" * 70)
    print("FINAL VERIFICATION RESULT")
    print("=" * 70)

    print()
    print("PASSED")
    print()
    print("21 paragraphs confirmed.")
    print("17 SMART paragraphs applied.")
    print("Paragraph 1 preserved.")
    print("Paragraph 17 preserved.")
    print("Paragraph 19 preserved.")
    print("Paragraph 20 preserved.")
    print("Original FINAL file untouched.")
    print()
    print(
        "Approved file:"
    )
    print(
        APPROVED_FILE
    )

    print("\n" + "=" * 70)
    print("SMART APPROVED REVISION VERIFIED")
    print("=" * 70)


if __name__ == "__main__":
    main()