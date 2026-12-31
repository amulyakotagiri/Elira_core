from creative_memory.memory import Memory
from creative_memory.memory_manager import MemoryManager
from creative_memory.consolidator import MemoryConsolidator


def main():

    print()
    print("=" * 60)
    print("ELIRA MEMORY PHASE 2G")
    print("CONSOLIDATION TEST")
    print("=" * 60)

    manager = MemoryManager()

    consolidator = MemoryConsolidator(
        manager
    )

    # =========================================================
    # INITIAL DATABASE STATE
    # =========================================================

    initial_count = (
        manager.database.count()
    )

    print()
    print("INITIAL STATE")
    print("-" * 60)

    print(
        "SQLite memories:",
        initial_count
    )

    # =========================================================
    # IMPORTANT MEMORY
    # =========================================================

    important_memory = Memory(

        category="Preference",

        title="Writing Style",

        content=(
            "The author prefers dark fantasy "
            "with cinematic descriptions."
        ),

        source="User",

        importance=8,

        confidence=0.95,

        tags=[
            "writing",
            "style",
            "permanent",
        ],

        scope="global",

        provenance={
            "source": "phase2g_test",
            "agent": "creative",
        },
    )

    # =========================================================
    # TEMPORARY MEMORY
    # =========================================================

    temporary_memory = Memory(

        category="Temporary",

        title="Current Thought",

        content=(
            "Try a different opening sentence."
        ),

        source="Session",

        importance=3,

        confidence=0.5,

        tags=[
            "temporary"
        ],

        scope="session",
    )

    # =========================================================
    # ADD TO SHORT-TERM
    # =========================================================

    manager.add_short(
        important_memory
    )

    manager.add_short(
        temporary_memory
    )

    print()
    print("SHORT-TERM MEMORY")
    print("-" * 60)

    print(
        "Short-term memories:",
        len(
            manager.short.all()
        )
    )

    assert (
        len(
            manager.short.all()
        )
        == 2
    )

    print(
        "Short-term insertion: PASSED"
    )

    # =========================================================
    # TEST SHOULD CONSOLIDATE
    # =========================================================

    assert (
        consolidator.should_consolidate(
            important_memory
        )
        is True
    )

    assert (
        consolidator.should_consolidate(
            temporary_memory
        )
        is False
    )

    print(
        "Consolidation decision: PASSED"
    )

    # =========================================================
    # CONSOLIDATE
    # =========================================================

    results = (
        consolidator.consolidate_short_term()
    )

    print()
    print("CONSOLIDATION RESULTS")
    print("-" * 60)

    for result in results:

        print(
            "Saved:",
            result["saved"],
            "|",
            "Duplicate:",
            result.get(
                "duplicate",
                False
            ),
            "|",
            result["reason"],
        )

    # =========================================================
    # RESULT SUMMARY
    # =========================================================

    summary = (
        consolidator.summarize_results(
            results
        )
    )

    print()
    print("SUMMARY")
    print("-" * 60)

    print(
        "Total:",
        summary["total"]
    )

    print(
        "Saved:",
        summary["saved"]
    )

    print(
        "Duplicates:",
        summary["duplicates"]
    )

    print(
        "Skipped:",
        summary["skipped"]
    )

    # =========================================================
    # VERIFY IMPORTANT MEMORY
    # =========================================================

    assert summary["saved"] >= 1

    print(
        "Important memory promotion: PASSED"
    )

    # =========================================================
    # VERIFY TEMPORARY MEMORY
    # =========================================================

    temporary_saved = any(
        result.get("memory") is temporary_memory
        and result.get("saved") is True
        for result in results
    )

    assert temporary_saved is False

    print(
        "Temporary memory protection: PASSED"
    )

    # =========================================================
    # VERIFY DATABASE
    # =========================================================

    final_count = (
        manager.database.count()
    )

    print()
    print("DATABASE")
    print("-" * 60)

    print(
        "Initial count:",
        initial_count
    )

    print(
        "Final count:",
        final_count
    )

    assert final_count >= initial_count

    print(
        "SQLite persistence: PASSED"
    )

    # =========================================================
    # VERIFY SEMANTIC RETRIEVAL
    # =========================================================

    results = manager.semantic_retrieve(
        "What writing style does the author prefer?",
        3
    )

    print()
    print("SEMANTIC RETRIEVAL")
    print("-" * 60)

    print(
        "Retrieved:",
        len(results)
    )

    assert len(results) >= 1

    for memory, score in results:

        print(
            memory.title,
            "| score=",
            round(
                score,
                3
            )
        )

    print(
        "Semantic retrieval after consolidation: PASSED"
    )

    # =========================================================
    # FINAL
    # =========================================================

    print()
    print("=" * 60)
    print("PHASE 2G STATUS: SUCCESS")
    print("=" * 60)


if __name__ == "__main__":

    main()