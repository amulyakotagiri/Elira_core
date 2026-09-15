from chapter.chapter_manager import ChapterManager
from pathlib import Path


print()
print("========================================")
print("ELIRA CHAPTER 5 CLEANUP VERIFICATION")
print("========================================")


# ============================================================
# LOAD ORIGINAL
# ============================================================

chapters = ChapterManager()

chapter = chapters.get_chapter(5)

if chapter is None:
    print("ERROR: Chapter 5 not found.")
    raise SystemExit


original = getattr(
    chapter,
    "draft",
    ""
)

if not isinstance(original, str):
    original = str(original or "")

original = original.strip()


# ============================================================
# LOAD CLEANED COPY
# ============================================================

cleaned_path = Path(
    "output/revisions/Chapter_5_The_Escape_Cleaned.txt"
)

if not cleaned_path.exists():

    print()
    print("ERROR: Cleaned file not found.")

    print(
        cleaned_path
    )

    raise SystemExit


cleaned = cleaned_path.read_text(
    encoding="utf-8"
).strip()


# ============================================================
# SPLIT
# ============================================================

original_paragraphs = [
    p.strip()
    for p in original.split("\n\n")
    if p.strip()
]

cleaned_paragraphs = [
    p.strip()
    for p in cleaned.split("\n\n")
    if p.strip()
]


print()
print(
    "Original paragraphs:",
    len(original_paragraphs)
)

print(
    "Cleaned paragraphs:",
    len(cleaned_paragraphs)
)

print(
    "Original words:",
    len(original.split())
)

print(
    "Cleaned words:",
    len(cleaned.split())
)


# ============================================================
# VERIFY COUNTS
# ============================================================

if len(original_paragraphs) != 22:
    print("ERROR: Original paragraph count is not 22.")
    raise SystemExit

if len(cleaned_paragraphs) != 21:
    print("ERROR: Cleaned paragraph count is not 21.")
    raise SystemExit


# ============================================================
# VERIFY EVERYTHING BEFORE PARAGRAPH 20
# ============================================================

for i in range(19):

    if (
        original_paragraphs[i]
        != cleaned_paragraphs[i]
    ):

        print()
        print(
            f"ERROR: Paragraph {i + 1} changed."
        )

        raise SystemExit


print()
print(
    "Paragraphs 1-19: UNCHANGED"
)


# ============================================================
# VERIFY EVERYTHING AFTER REMOVED PARAGRAPH
# ============================================================

for i in range(19, 21):

    original_index = i + 1

    if (
        original_paragraphs[original_index]
        != cleaned_paragraphs[i]
    ):

        print()
        print(
            f"ERROR: Original paragraph "
            f"{original_index + 1} changed."
        )

        raise SystemExit


print(
    "Paragraphs 21-22: UNCHANGED"
)


# ============================================================
# VERIFY REMOVED PARAGRAPH
# ============================================================

removed = original_paragraphs[19]

if removed in cleaned_paragraphs:

    print()
    print(
        "ERROR: Paragraph 20 still exists."
    )

    raise SystemExit


print(
    "Paragraph 20: REMOVED"
)


# ============================================================
# FINAL RESULT
# ============================================================

print()
print(
    "========================================"
)

print(
    "VERIFICATION PASSED"
)

print(
    "========================================"
)

print()
print(
    "Only paragraph 20 was removed."
)

print(
    "No other paragraph was modified."
)

print(
    "Original Chapter 5 remains untouched."
)

print()
print(
    "Cleaned copy:"
)

print(
    cleaned_path
)

print()
print(
    "========================================"
)