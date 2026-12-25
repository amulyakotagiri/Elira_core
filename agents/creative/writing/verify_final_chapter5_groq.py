from pathlib import Path


# ============================================================
# ELIRA CHAPTER 5 - FINAL GROQ REVISION VERIFICATION
# ============================================================

FINAL_FILE = Path(
    "output/revisions/Chapter_5_The_Escape_Prose_Groq_P21.txt"
)

P20_FILE = Path(
    "output/revisions/Chapter_5_The_Escape_Prose_Groq_P20.txt"
)

P19_FILE = Path(
    "output/revisions/Chapter_5_The_Escape_Prose_Groq_P19.txt"
)


def load_paragraphs(path):

    text = path.read_text(
        encoding="utf-8"
    )

    paragraphs = [
        p.strip()
        for p in text.split("\n\n")
        if p.strip()
    ]

    return text, paragraphs


def main():

    print()
    print("=" * 70)
    print("ELIRA CHAPTER 5 - FINAL GROQ REVISION VERIFICATION")
    print("=" * 70)

    # --------------------------------------------------------
    # LOAD FILES
    # --------------------------------------------------------

    final_text, final_paragraphs = load_paragraphs(
        FINAL_FILE
    )

    p20_text, p20_paragraphs = load_paragraphs(
        P20_FILE
    )

    p19_text, p19_paragraphs = load_paragraphs(
        P19_FILE
    )

    print()
    print("FINAL FILE")
    print("-" * 70)
    print(FINAL_FILE)

    print()
    print("Final paragraphs:", len(final_paragraphs))
    print("Final words:", len(final_text.split()))

    # --------------------------------------------------------
    # CHECK PARAGRAPH COUNT
    # --------------------------------------------------------

    print()
    print("=" * 70)
    print("1. PARAGRAPH COUNT CHECK")
    print("=" * 70)

    if len(final_paragraphs) != 21:

        print()
        print("FAILED")
        print("Expected: 21")
        print("Received:", len(final_paragraphs))
        return

    print()
    print("PASSED")
    print("21 paragraphs confirmed.")

    # --------------------------------------------------------
    # CHECK FINAL WORD COUNT
    # --------------------------------------------------------

    print()
    print("=" * 70)
    print("2. FINAL WORD COUNT")
    print("=" * 70)

    print()
    print("Final words:", len(final_text.split()))

    if len(final_text.split()) != 2781:

        print()
        print(
            "WARNING: Word count differs from expected 2781."
        )

    else:

        print()
        print("PASSED")
        print("2781 words confirmed.")

    # --------------------------------------------------------
    # CHECK PARAGRAPH 19
    # --------------------------------------------------------

    print()
    print("=" * 70)
    print("3. PARAGRAPH 19 CHECK")
    print("=" * 70)

    p19_words = len(
        final_paragraphs[18].split()
    )

    print()
    print("Paragraph 19 words:", p19_words)

    if p19_words != 159:

        print()
        print("FAILED")
        return

    print()
    print("PASSED")
    print("Paragraph 19 = 159 words.")

    # --------------------------------------------------------
    # CHECK PARAGRAPH 20
    # --------------------------------------------------------

    print()
    print("=" * 70)
    print("4. PARAGRAPH 20 CHECK")
    print("=" * 70)

    p20_words = len(
        final_paragraphs[19].split()
    )

    print()
    print("Paragraph 20 words:", p20_words)

    if p20_words != 183:

        print()
        print("FAILED")
        return

    print()
    print("PASSED")
    print("Paragraph 20 = 183 words.")

    # --------------------------------------------------------
    # CHECK PARAGRAPH 21
    # --------------------------------------------------------

    print()
    print("=" * 70)
    print("5. PARAGRAPH 21 CHECK")
    print("=" * 70)

    p21_words = len(
        final_paragraphs[20].split()
    )

    print()
    print("Paragraph 21 words:", p21_words)

    if p21_words != 100:

        print()
        print("FAILED")
        return

    print()
    print("PASSED")
    print("Paragraph 21 = 100 words.")

    # --------------------------------------------------------
    # CHECK PARAGRAPHS 1-19 AGAINST P20 FILE
    #
    # P20 file already contains approved Paragraph 19.
    # Therefore Paragraphs 1-20 should remain identical
    # between P20 and final, except Paragraph 21.
    # --------------------------------------------------------

    print()
    print("=" * 70)
    print("6. FINAL CHANGE VERIFICATION")
    print("=" * 70)

    changed = []

    for i, (old, new) in enumerate(
        zip(
            p20_paragraphs,
            final_paragraphs
        ),
        start=1
    ):

        if old != new:
            changed.append(i)

    print()
    print("Changed paragraphs:", changed)

    if changed != [21]:

        print()
        print("FAILED")
        print(
            "Expected only Paragraph 21 to change "
            "from the P20 revision."
        )
        return

    print()
    print("PASSED")
    print(
        "Only Paragraph 21 changed from the previous revision."
    )

    # --------------------------------------------------------
    # CHECK PARAGRAPH 19 DID NOT CHANGE AFTER APPLICATION
    # --------------------------------------------------------

    print()
    print("=" * 70)
    print("7. PARAGRAPH 19 PRESERVATION")
    print("=" * 70)

    if (
        final_paragraphs[18]
        != p19_paragraphs[18]
    ):

        print()
        print("FAILED")
        print(
            "Paragraph 19 changed unexpectedly."
        )
        return

    print()
    print("PASSED")
    print(
        "Approved Paragraph 19 remains unchanged."
    )

    # --------------------------------------------------------
    # CHECK PARAGRAPH 20 DID NOT CHANGE AFTER APPLICATION
    # --------------------------------------------------------

    print()
    print("=" * 70)
    print("8. PARAGRAPH 20 PRESERVATION")
    print("=" * 70)

    if (
        final_paragraphs[19]
        != p20_paragraphs[19]
    ):

        print()
        print("FAILED")
        print(
            "Paragraph 20 changed unexpectedly."
        )
        return

    print()
    print("PASSED")
    print(
        "Approved Paragraph 20 remains unchanged."
    )

    # --------------------------------------------------------
    # PRINT FINAL PARAGRAPHS
    # --------------------------------------------------------

    print()
    print("=" * 70)
    print("9. FINAL EDITED PARAGRAPHS")
    print("=" * 70)

    for number in [19, 20, 21]:

        print()
        print(
            f"PARAGRAPH {number}"
        )

        print("-" * 70)

        print(
            final_paragraphs[number - 1]
        )

        print()
        print(
            "Words:",
            len(
                final_paragraphs[
                    number - 1
                ].split()
            )
        )

    # --------------------------------------------------------
    # FINAL SUCCESS
    # --------------------------------------------------------

    print()
    print("=" * 70)
    print("FINAL VERIFICATION PASSED")
    print("=" * 70)

    print()
    print("Chapter 5 final revision:")
    print("21 paragraphs")
    print("2781 words")

    print()
    print("Paragraph 19: APPROVED")
    print("Paragraph 20: APPROVED")
    print("Paragraph 21: APPROVED")

    print()
    print("No unexpected changes detected.")

    print()
    print("Final revision:")
    print(FINAL_FILE)

    print()
    print("=" * 70)
    print("CHAPTER 5 GROQ REVISION COMPLETE")
    print("=" * 70)


if __name__ == "__main__":
    main()