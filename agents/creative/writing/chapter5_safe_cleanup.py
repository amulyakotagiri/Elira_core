from chapter.chapter_manager import ChapterManager
from pathlib import Path


print()
print("========================================")
print("ELIRA CHAPTER 5 SAFE CLEANUP")
print("========================================")


# ============================================================
# LOAD CHAPTER
# ============================================================

chapters = ChapterManager()

chapter = chapters.get_chapter(5)

if chapter is None:
    print("ERROR: Chapter 5 not found.")
    raise SystemExit


text = getattr(
    chapter,
    "draft",
    ""
)

if not isinstance(text, str):
    text = str(text or "")

text = text.strip()


# ============================================================
# SPLIT PARAGRAPHS
# ============================================================

paragraphs = [
    p.strip()
    for p in text.split("\n\n")
    if p.strip()
]


print()
print(
    "Original paragraphs:",
    len(paragraphs)
)

print(
    "Original words:",
    len(text.split())
)


# ============================================================
# SAFETY CHECK
# ============================================================

if len(paragraphs) != 22:

    print()
    print(
        "ERROR: Expected exactly 22 paragraphs."
    )

    print(
        "Found:",
        len(paragraphs)
    )

    print()
    print(
        "NO CHANGES MADE."
    )

    raise SystemExit


# ============================================================
# REMOVE ONLY PARAGRAPH 20
# ============================================================

removed_paragraph = paragraphs[19]

print()
print(
    "Removing paragraph: 20"
)

print(
    "Removed words:",
    len(
        removed_paragraph.split()
    )
)

print()
print(
    "Removed paragraph preview:"
)

print(
    removed_paragraph[:500]
)


cleaned_paragraphs = (
    paragraphs[:19]
    + paragraphs[20:]
)


# ============================================================
# BUILD CLEANED TEXT
# ============================================================

cleaned_text = "\n\n".join(
    cleaned_paragraphs
).strip()


# ============================================================
# VERIFY
# ============================================================

print()
print(
    "========================================"
)

print(
    "CLEANUP VERIFICATION"
)

print(
    "========================================"
)

print(
    "Original paragraphs:",
    len(paragraphs)
)

print(
    "Cleaned paragraphs:",
    len(cleaned_paragraphs)
)

print(
    "Original words:",
    len(text.split())
)

print(
    "Cleaned words:",
    len(cleaned_text.split())
)


# ============================================================
# VERIFY PARAGRAPH 19
# ============================================================

original_19 = paragraphs[18]
cleaned_19 = cleaned_paragraphs[18]

if original_19 == cleaned_19:

    print(
        "Paragraph 19: UNCHANGED"
    )

else:

    print(
        "ERROR: Paragraph 19 changed!"
    )

    raise SystemExit


# ============================================================
# VERIFY PARAGRAPH 21
# ============================================================

original_21 = paragraphs[20]
cleaned_21 = cleaned_paragraphs[19]

if original_21 == cleaned_21:

    print(
        "Paragraph 21: UNCHANGED"
    )

else:

    print(
        "ERROR: Paragraph 21 changed!"
    )

    raise SystemExit


# ============================================================
# VERIFY PARAGRAPH 22
# ============================================================

original_22 = paragraphs[21]
cleaned_22 = cleaned_paragraphs[20]

if original_22 == cleaned_22:

    print(
        "Paragraph 22: UNCHANGED"
    )

else:

    print(
        "ERROR: Paragraph 22 changed!"
    )

    raise SystemExit


# ============================================================
# SAVE AS NEW FILE
# ============================================================

output_dir = Path(
    "output"
) / "revisions"

output_dir.mkdir(
    parents=True,
    exist_ok=True
)


output_file = (
    output_dir
    / "Chapter_5_The_Escape_Cleaned.txt"
)


output_file.write_text(
    cleaned_text,
    encoding="utf-8"
)


# ============================================================
# FINAL RESULT
# ============================================================

print()
print(
    "========================================"
)

print(
    "CLEANUP COMPLETE"
)

print(
    "========================================"
)

print()
print(
    "Success: True"
)

print(
    "Original paragraphs:",
    len(paragraphs)
)

print(
    "Cleaned paragraphs:",
    len(cleaned_paragraphs)
)

print(
    "Original words:",
    len(text.split())
)

print(
    "Cleaned words:",
    len(cleaned_text.split())
)

print()
print(
    "Original Chapter 5:"
)

print(
    "NOT MODIFIED"
)

print()
print(
    "Cleaned copy saved to:"
)

print(
    output_file
)

print()
print(
    "========================================"
)
