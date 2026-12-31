from creative_memory.memory_manager import MemoryManager
from creative_memory.context import MemoryContext


def main():

    print()
    print("=" * 60)
    print("ELIRA MEMORY PHASE 2I")
    print("CONTEXT CONSTRUCTION TEST")
    print("=" * 60)

    manager = MemoryManager()

    context = MemoryContext(
        manager
    )

    query = (
        "Who escaped from the prison tower "
        "and what happened afterward?"
    )

    print()
    print("QUERY")
    print("-" * 60)
    print(query)

    # =========================================================
    # RETRIEVAL
    # =========================================================

    results = context.retrieve(
        query,
        limit=5
    )

    print()
    print("RETRIEVAL")
    print("-" * 60)

    print(
        "Retrieved:",
        len(results)
    )

    assert len(results) >= 1

    print(
        "Context retrieval: PASSED"
    )

    # =========================================================
    # STRUCTURED CONTEXT
    # =========================================================

    structured = (
        context.structured_context(
            query,
            limit=5
        )
    )

    print()
    print("STRUCTURED CONTEXT")
    print("-" * 60)

    print(
        "Structured memories:",
        len(structured)
    )

    assert len(structured) >= 1

    required_fields = {
        "category",
        "title",
        "content",
        "importance",
        "confidence",
        "relevance",
        "scope",
        "provenance",
    }

    assert required_fields.issubset(
        structured[0].keys()
    )

    print(
        "Structured context: PASSED"
    )

    # =========================================================
    # TEXT CONTEXT
    # =========================================================

    text_context = (
        context.build_context(
            query,
            limit=5,
            max_characters=12000
        )
    )

    print()
    print("TEXT CONTEXT")
    print("-" * 60)

    print(
        "Characters:",
        len(text_context)
    )

    assert len(text_context) <= 12000

    assert (
        "No relevant memory"
        not in text_context
    )

    print(
        "Bounded text context: PASSED"
    )

    # =========================================================
    # PROMPT SECTION
    # =========================================================

    prompt = (
        context.prompt_section(
            query,
            limit=5
        )
    )

    print()
    print("PROMPT SECTION")
    print("-" * 60)

    assert (
        prompt.startswith(
            "RELEVANT ELIRA MEMORY"
        )
    )

    assert (
        "======================"
        in prompt
    )

    print(
        "Prompt construction: PASSED"
    )

    # =========================================================
    # DUPLICATION TEST
    # =========================================================

    deduplicated = (
        context._deduplicate(
            results + results
        )
    )

    assert (
        len(deduplicated)
        == len(results)
    )

    print(
        "Context deduplication: PASSED"
    )

    # =========================================================
    # FINAL
    # =========================================================

    print()
    print("=" * 60)
    print("PHASE 2I STATUS: SUCCESS")
    print("=" * 60)


if __name__ == "__main__":
    main()
