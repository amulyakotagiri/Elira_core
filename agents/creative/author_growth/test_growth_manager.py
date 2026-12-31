from creative_memory.memory_manager import MemoryManager
from author_growth.growth_manager import GrowthManager
from writing.writing_critic import WritingCritique


print("=" * 50)
print("ELIRA GROWTH MANAGER TEST")
print("=" * 50)


# ---------------------------------------------------------
# CREATE MEMORY SYSTEM
# ---------------------------------------------------------

memory_manager = MemoryManager()

growth_manager = GrowthManager(
    memory_manager
)


# ---------------------------------------------------------
# CREATE SAMPLE CRITIQUE
# ---------------------------------------------------------

critique = WritingCritique(

    overall_score=6.5,

    strengths=[
        "Strong atmospheric descriptions",
        "Good visual imagination"
    ],

    weaknesses=[
        "Repetitive descriptions",
        "Run-on sentences",
        "Limited dialogue"
    ],

    pacing=(
        "The pacing slows because of repeated "
        "descriptions."
    ),

    character=(
        "The secondary character needs more agency."
    ),

    dialogue=(
        "Dialogue is too limited during action scenes."
    ),

    prose=(
        "The prose has strong imagery but needs "
        "tighter sentence construction."
    ),

    world_building=(
        "The setting is atmospheric but could use "
        "more distinctive details."
    ),

    consistency=(
        "Several scenes repeat the same sequence "
        "of events."
    ),

    suggestions=[
        "Remove repeated paragraphs",
        "Break long sentences into shorter sentences",
        "Add meaningful dialogue"
    ],

    author_growth=(
        "Focus on structural revision and technical "
        "discipline rather than adding more description."
    )
)


# ---------------------------------------------------------
# PROCESS CRITIQUE
# ---------------------------------------------------------

profile = growth_manager.process_critique(
    critique,
    chapter_number=5
)


# ---------------------------------------------------------
# DISPLAY PROFILE
# ---------------------------------------------------------

print()
print("AUTHOR GROWTH PROFILE")
print("-" * 50)

print(
    "Critiques:",
    profile.critique_count
)

print(
    "Strengths:",
    len(profile.strengths)
)

print(
    "Weaknesses:",
    len(profile.weaknesses)
)

print(
    "Recurring Issues:",
    len(profile.recurring_issues)
)

print(
    "Priorities:",
    len(profile.priorities)
)

print(
    "Exercises:",
    len(profile.exercises)
)

print(
    "Overall Score:",
    profile.scores.get(
        "overall"
    )
)


# ---------------------------------------------------------
# DATABASE
# ---------------------------------------------------------

print()
print("PERSISTENT MEMORY")
print("-" * 50)

print(
    "SQLite memories:",
    memory_manager.database.count()
)

print(
    "pgvector embeddings:",
    memory_manager.vector_store.count()
)


# ---------------------------------------------------------
# SEMANTIC SEARCH
# ---------------------------------------------------------

print()
print("SEMANTIC SEARCH")
print("-" * 50)

results = memory_manager.semantic_retrieve(
    "What writing problems does the author repeatedly have?",
    5
)

for memory, score in results:

    print(
        memory.title,
        "| score=",
        round(score, 3)
    )

    print(
        " ",
        memory.content[:150]
    )


print()
print("=" * 50)
print("GROWTH MANAGER TEST COMPLETE")
print("=" * 50)
