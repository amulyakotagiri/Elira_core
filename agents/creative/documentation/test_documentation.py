from documentation.documentation_engine import DocumentationEngine

docs = DocumentationEngine()

docs.add_note(
    "Character",
    "John is afraid of heights."
)

docs.add_note(
    "World",
    "Lumina is the capital city."
)

docs.add_note(
    "Chapter",
    "Chapter 3 introduces the dragon."
)

docs.add_note(
    "Character",
    "Alice never lies."
)

print("All Notes:")
print(docs.get_notes())

print()

print("Character Notes:")
print(docs.get_notes_by_category("Character"))

print()

print("Summary:")
print(docs.summary())