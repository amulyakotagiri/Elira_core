from pathlib import Path
from chapter.chapter_manager import ChapterManager
from writing.paragraph_ai_editor import ParagraphAIEditor


print()
print("========================================")
print("ELIRA CHAPTER 5 PROSE CLEANUP")
print("========================================")


# ============================================================
# LOAD ORIGINAL CHAPTER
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
# LOAD SAFE CLEANED COPY
# ============================================================

cleaned_path = Path(
    "output/revisions/Chapter_5_The_Escape_Cleaned.txt"
)

if not cleaned_path.exists():

    print(
        "ERROR: Safe cleaned copy does not exist."
    )

    raise SystemExit


text = cleaned_path.read_text(
    encoding="utf-8"
).strip()


paragraphs = [
    p.strip()
    for p in text.split("\n\n")
    if p.strip()
]


print()
print(
    "Cleaned paragraphs:",
    len(paragraphs)
)

print(
    "Cleaned words:",
    len(text.split())
)


# ============================================================
# SAFETY CHECK
# ============================================================

if len(paragraphs) != 21:

    print(
        "ERROR: Expected 21 paragraphs."
    )

    raise SystemExit


# ============================================================
# CREATE AI EDITOR
# ============================================================

editor = ParagraphAIEditor()


# ============================================================
# EDIT PARAGRAPH 19
#
# This is paragraph 19 in the CLEANED chapter.
# It was paragraph 19 in the original chapter.
# ============================================================

print()
print("========================================")
print("EDITING CLEANED PARAGRAPH 19")
print("========================================")

result_19 = editor.edit(
    paragraphs[18],
    (
        "Perform a careful line edit only. "
        "Break run-on sentences and remove repeated "
        "phrasing such as repeated darkness, fear, "
        "heart pounding, and forced movement. "
        "Preserve the luminescent mushrooms, corridor, "
        "Alice, damp earth, dripping water, and the "
        "feeling that they are being herded deeper "
        "into Aetheria. "
        "Do not add dialogue. "
        "Do not add events. "
        "Do not summarize."
    )
)


print()
print(
    "Paragraph 19 success:",
    result_19.success
)


# ============================================================
# EDIT PARAGRAPH 20
#
# This is ORIGINAL paragraph 21.
# It contains the important transition to the
# underground sculpture chamber.
# ============================================================

print()
print("========================================")
print("EDITING CLEANED PARAGRAPH 20")
print("========================================")

result_20 = editor.edit(
    paragraphs[19],
    (
        "Perform a careful line edit only. "
        "Preserve the transition into the vast underground "
        "chamber and the twisted sculptures. "
        "Remove repetitive corridor descriptions, "
        "repeated mushroom imagery, repeated statements "
        "about protecting Alice, and unnecessary filter "
        "phrases. "
        "Keep the same events and dark-fantasy atmosphere. "
        "Do not add new events. "
        "Do not summarize."
    )
)


print()
print(
    "Paragraph 20 success:",
    result_20.success
)


# ============================================================
# DO NOT EDIT FINAL PARAGRAPH
# ============================================================

print()
print("========================================")
print("FINAL PARAGRAPH")
print("========================================")

print(
    "Paragraph 21 will remain unchanged."
)


# ============================================================
# BUILD PROPOSED CHAPTER
# ============================================================

proposed = list(paragraphs)


if result_19.success:

    proposed[18] = result_19.revised_text


if result_20.success:

    proposed[19] = result_20.revised_text


proposed_text = "\n\n".join(
    proposed
).strip()


# ============================================================
# LENGTH CHECK
# ============================================================

original_words = len(
    text.split()
)

proposed_words = len(
    proposed_text.split()
)

ratio = (
    proposed_words
    / original_words
)


print()
print("========================================")
print("CHAPTER LENGTH CHECK")
print("========================================")

print(
    "Original cleaned words:",
    original_words
)

print(
    "Proposed words:",
    proposed_words
)

print(
    "Ratio:",
    f"{ratio:.3f}"
)


# ============================================================
# SAFE CHAPTER LIMIT
# ============================================================

if (
    ratio < 0.90
    or ratio > 1.05
):

    print()
    print(
        "WARNING: Proposed chapter outside safe range."
    )

    print(
        "Required ratio: 0.90 - 1.05"
    )

    print()
    print(
        "No revised chapter will be saved."
    )

    raise SystemExit


# ============================================================
# SAVE PROPOSED VERSION
# ============================================================

output_path = Path(
    "output/revisions/"
    "Chapter_5_The_Escape_Prose_Cleaned.txt"
)

output_path.parent.mkdir(
    parents=True,
    exist_ok=True
)

output_path.write_text(
    proposed_text,
    encoding="utf-8"
)


# ============================================================
# FINAL SAFETY CHECK
# ============================================================

print()
print("========================================")
print("PROSE CLEANUP COMPLETE")
print("========================================")

print()
print(
    "Paragraphs:",
    len(proposed)
)

print(
    "Words:",
    proposed_words
)

print(
    "Paragraph 19 AI edited:",
    result_19.success
)

print(
    "Paragraph 20 AI edited:",
    result_20.success
)

print(
    "Final paragraph unchanged: True"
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
    "Proposed revision saved to:"
)

print(
    output_path
)

print()
print(
    "========================================"
)