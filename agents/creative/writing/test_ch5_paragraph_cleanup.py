from chapter.chapter_manager import ChapterManager
from writing.paragraph_ai_editor import ParagraphAIEditor


print()
print("========================================")
print("ELIRA CHAPTER 5 PARAGRAPH CLEANUP")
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
# VERIFY EXPECTED PARAGRAPHS
# ============================================================

if len(paragraphs) < 21:

    print()
    print(
        "ERROR: Expected at least 21 paragraphs."
    )

    print(
        "Found:",
        len(paragraphs)
    )

    raise SystemExit


# ============================================================
# SHOW TARGET PARAGRAPHS
# ============================================================

for number in [19, 20, 21]:

    paragraph = paragraphs[number - 1]

    print()
    print(
        "========================================"
    )

    print(
        f"PARAGRAPH {number}"
    )

    print(
        "========================================"
    )

    print(
        "Words:",
        len(paragraph.split())
    )

    print()
    print(paragraph)


# ============================================================
# CREATE EDITOR
# ============================================================

editor = ParagraphAIEditor()


# ============================================================
# EDIT PARAGRAPH 19
# ============================================================

print()
print(
    "========================================"
)

print(
    "EDITING PARAGRAPH 19"
)

print(
    "========================================"
)

result_19 = editor.edit(
    paragraphs[18],
    (
        "Tighten repetitive sensory description. "
        "Keep the corridor, mushrooms, Alice, damp air, "
        "and sense of being watched. "
        "Improve sentence structure and pacing. "
        "Do not add new events."
    )
)


print()
print(
    "Paragraph 19 success:",
    result_19.success
)


# ============================================================
# EDIT PARAGRAPH 21
# ============================================================

print()
print(
    "========================================"
)

print(
    "EDITING PARAGRAPH 21"
)

print(
    "========================================"
)

result_21 = editor.edit(
    paragraphs[20],
    (
        "Tighten the repeated corridor description. "
        "Preserve the transition into the vast underground "
        "sculpture chamber because it is important. "
        "Improve pacing, sentence structure, and prose. "
        "Do not add new plot events."
    )
)


print()
print(
    "Paragraph 21 success:",
    result_21.success
)


# ============================================================
# DO NOT EDIT PARAGRAPH 20
# ============================================================

print()
print(
    "========================================"
)

print(
    "PARAGRAPH 20"
)

print(
    "========================================"
)

print(
    "Paragraph 20 will NOT be sent to the AI."
)

print(
    "It is the duplicate paragraph and will be removed "
    "only after the AI edits have been verified."
)


# ============================================================
# DISPLAY RESULTS
# ============================================================

print()
print(
    "========================================"
)

print(
    "RESULTS"
)

print(
    "========================================"
)


print()
print(
    "PARAGRAPH 19 RESULT"
)

print(
    "Success:",
    result_19.success
)

print(
    "Original words:",
    len(
        result_19.original_text.split()
    )
)

print(
    "Revised words:",
    len(
        result_19.revised_text.split()
    )
)

print()

if result_19.success:
    print(result_19.revised_text)
else:
    print(
        "Paragraph 19 was preserved."
    )


print()
print(
    "PARAGRAPH 21 RESULT"
)

print(
    "Success:",
    result_21.success
)

print(
    "Original words:",
    len(
        result_21.original_text.split()
    )
)

print(
    "Revised words:",
    len(
        result_21.revised_text.split()
    )
)

print()

if result_21.success:
    print(result_21.revised_text)
else:
    print(
        "Paragraph 21 was preserved."
    )


# ============================================================
# SAFETY
# ============================================================

print()
print(
    "========================================"
)

print(
    "SAFETY CHECK"
)

print(
    "========================================"
)

print(
    "Chapter 5 has NOT been modified."
)

print(
    "Original manuscript remains untouched."
)

print()
print(
    "========================================"
)

print(
    "TEST COMPLETE"
)

print(
    "========================================"
)