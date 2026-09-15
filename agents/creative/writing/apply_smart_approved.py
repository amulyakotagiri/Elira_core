from pathlib import Path


# ============================================================
# ELIRA CHAPTER 5 - APPLY APPROVED SMART REVISION
# ============================================================

BASE_FILE = Path(
    "output/revisions/Chapter_5_The_Escape_FINAL.txt"
)

SMART_FILE = Path(
    "output/revisions/Chapter_5_The_Escape_SMART_TEST.txt"
)

OUTPUT_FILE = Path(
    "output/revisions/Chapter_5_The_Escape_SMART_APPROVED.txt"
)


# ============================================================
# CONFIGURATION
# ============================================================

# SMART paragraphs that are approved for application.
#
# Paragraph 19 is intentionally excluded because the SMART
# comparison introduced a grammatical comma-splice issue.
#
# Paragraph 20 is unchanged and therefore does not need
# to be replaced.
#
APPROVED_SMART_PARAGRAPHS = {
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


# ============================================================
# HELPERS
# ============================================================

def load_paragraphs(path: Path):

    if not path.exists():
        raise FileNotFoundError(
            f"File not found: {path}"
        )

    text = path.read_text(
        encoding="utf-8"
    )

    paragraphs = [
        paragraph.strip()
        for paragraph in text.split("\n\n")
        if paragraph.strip()
    ]

    return text, paragraphs


def word_count(text: str) -> int:

    return len(text.split())


# ============================================================
# MAIN
# ============================================================

def main():

    print("=" * 70)
    print("ELIRA CHAPTER 5 - APPLY APPROVED SMART REVISION")
    print("=" * 70)

    # --------------------------------------------------------
    # LOAD FILES
    # --------------------------------------------------------

    print("\nLoading files...")

    base_text, base_paragraphs = load_paragraphs(
        BASE_FILE
    )

    smart_text, smart_paragraphs = load_paragraphs(
        SMART_FILE
    )

    print(f"Base file:")
    print(f"  {BASE_FILE}")

    print(f"\nSMART candidate:")
    print(f"  {SMART_FILE}")

    # --------------------------------------------------------
    # BASIC VALIDATION
    # --------------------------------------------------------

    print("\n" + "=" * 70)
    print("1. INPUT VALIDATION")
    print("=" * 70)

    print(
        f"Base paragraphs:  {len(base_paragraphs)}"
    )

    print(
        f"SMART paragraphs: {len(smart_paragraphs)}"
    )

    if len(base_paragraphs) != 21:
        raise RuntimeError(
            "Base file must contain exactly 21 paragraphs."
        )

    if len(smart_paragraphs) != 21:
        raise RuntimeError(
            "SMART file must contain exactly 21 paragraphs."
        )

    print("\nPASSED")
    print("Both files contain exactly 21 paragraphs.")

    # --------------------------------------------------------
    # CREATE PROPOSED REVISION
    # --------------------------------------------------------

    proposed_paragraphs = base_paragraphs.copy()

    print("\n" + "=" * 70)
    print("2. APPLYING APPROVED SMART PARAGRAPHS")
    print("=" * 70)

    applied = []
    preserved = []

    for paragraph_number in range(1, 22):

        index = paragraph_number - 1

        if paragraph_number in APPROVED_SMART_PARAGRAPHS:

            original = base_paragraphs[index]
            smart = smart_paragraphs[index]

            if original == smart:

                preserved.append(paragraph_number)

                print(
                    f"Paragraph {paragraph_number}: "
                    f"NO CHANGE NEEDED"
                )

            else:

                proposed_paragraphs[index] = smart

                applied.append(paragraph_number)

                print(
                    f"Paragraph {paragraph_number}: "
                    f"SMART CHANGE APPLIED"
                )

        else:

            preserved.append(paragraph_number)

            print(
                f"Paragraph {paragraph_number}: "
                f"BASE VERSION PRESERVED"
            )

    # --------------------------------------------------------
    # EXPLICIT SAFETY CHECKS
    # --------------------------------------------------------

    print("\n" + "=" * 70)
    print("3. SAFETY CHECKS")
    print("=" * 70)

    # Paragraph 19 must remain exactly the same as FINAL.
    if proposed_paragraphs[18] != base_paragraphs[18]:

        raise RuntimeError(
            "SAFETY FAILURE: Paragraph 19 was modified."
        )

    print(
        "Paragraph 19 preserved: PASSED"
    )

    # Paragraph 20 must remain exactly the same as FINAL.
    if proposed_paragraphs[19] != base_paragraphs[19]:

        raise RuntimeError(
            "SAFETY FAILURE: Paragraph 20 was modified."
        )

    print(
        "Paragraph 20 preserved: PASSED"
    )

    # --------------------------------------------------------
    # CHANGE VERIFICATION
    # --------------------------------------------------------

    print("\n" + "=" * 70)
    print("4. CHANGE VERIFICATION")
    print("=" * 70)

    actual_changed = []

    for i in range(21):

        if base_paragraphs[i] != proposed_paragraphs[i]:

            actual_changed.append(i + 1)

    print(
        "Actually changed paragraphs:"
    )

    print(actual_changed)

    expected_changed = sorted(
        [
            paragraph
            for paragraph in APPROVED_SMART_PARAGRAPHS
            if base_paragraphs[paragraph - 1]
            != smart_paragraphs[paragraph - 1]
        ]
    )

    print(
        "\nExpected changed paragraphs:"
    )

    print(expected_changed)

    if actual_changed != expected_changed:

        raise RuntimeError(
            "SAFETY FAILURE: Unexpected paragraph changes detected."
        )

    print(
        "\nChange verification: PASSED"
    )

    # --------------------------------------------------------
    # VERIFY PARAGRAPH COUNTS
    # --------------------------------------------------------

    print("\n" + "=" * 70)
    print("5. FINAL STRUCTURE CHECK")
    print("=" * 70)

    if len(proposed_paragraphs) != 21:

        raise RuntimeError(
            "Final revision does not contain 21 paragraphs."
        )

    print(
        "Final paragraphs: 21"
    )

    print(
        "Paragraph count: PASSED"
    )

    # --------------------------------------------------------
    # BUILD OUTPUT
    # --------------------------------------------------------

    output_text = "\n\n".join(
        proposed_paragraphs
    )

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    OUTPUT_FILE.write_text(
        output_text,
        encoding="utf-8"
    )

    # --------------------------------------------------------
    # VERIFY OUTPUT
    # --------------------------------------------------------

    print("\n" + "=" * 70)
    print("6. OUTPUT VERIFICATION")
    print("=" * 70)

    saved_text, saved_paragraphs = load_paragraphs(
        OUTPUT_FILE
    )

    print(
        f"Output paragraphs: {len(saved_paragraphs)}"
    )

    print(
        f"Output words:      {word_count(saved_text)}"
    )

    if len(saved_paragraphs) != 21:

        raise RuntimeError(
            "Output verification failed: paragraph count changed."
        )

    # Check Paragraph 19.
    if saved_paragraphs[18] != base_paragraphs[18]:

        raise RuntimeError(
            "Output verification failed: Paragraph 19 changed."
        )

    # Check Paragraph 20.
    if saved_paragraphs[19] != base_paragraphs[19]:

        raise RuntimeError(
            "Output verification failed: Paragraph 20 changed."
        )

    print(
        "Paragraph 19 preservation: PASSED"
    )

    print(
        "Paragraph 20 preservation: PASSED"
    )

    # --------------------------------------------------------
    # SHOW WORD COUNTS
    # --------------------------------------------------------

    print("\n" + "=" * 70)
    print("7. WORD COUNT SUMMARY")
    print("=" * 70)

    print(
        f"Original FINAL words:  "
        f"{word_count(base_text)}"
    )

    print(
        f"SMART TEST words:      "
        f"{word_count(smart_text)}"
    )

    print(
        f"Approved SMART words:  "
        f"{word_count(saved_text)}"
    )

    print(
        f"Word difference from FINAL: "
        f"{word_count(saved_text) - word_count(base_text)}"
    )

    # --------------------------------------------------------
    # FINAL RESULT
    # --------------------------------------------------------

    print("\n" + "=" * 70)
    print("8. APPROVED SMART REVISION COMPLETE")
    print("=" * 70)

    print(
        f"\nApplied SMART paragraphs:"
    )

    print(
        sorted(actual_changed)
    )

    print(
        "\nPreserved Paragraph 19: YES"
    )

    print(
        "Preserved Paragraph 20: YES"
    )

    print(
        "\nOriginal FINAL file: NOT MODIFIED"
    )

    print(
        "SMART TEST file: NOT MODIFIED"
    )

    print(
        "\nNew approved file:"
    )

    print(
        OUTPUT_FILE
    )

    print("\n" + "=" * 70)
    print("SUCCESS")
    print("=" * 70)


if __name__ == "__main__":
    main()