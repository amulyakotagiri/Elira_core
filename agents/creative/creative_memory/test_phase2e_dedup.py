from creative_memory.memory import Memory
from creative_memory.governance import MemoryGovernance


def main():

    print("=" * 60)
    print("ELIRA MEMORY PHASE 2E")
    print("DEDUPLICATION TEST")
    print("=" * 60)

    governance = MemoryGovernance()

    # =====================================================
    # CREATE DUPLICATE MEMORIES
    # =====================================================

    memory_a = Memory(
        category="chapter",
        title="Tower Discovery",
        content="Elira discovered a hidden passage.",
        importance=7,
        confidence=0.80,
        access_count=2,
        scope="global",
        version=1,
    )

    memory_b = Memory(
        category="chapter",
        title="Tower Discovery",
        content="Elira discovered a hidden passage.",
        importance=9,
        confidence=0.95,
        access_count=8,
        scope="global",
        version=2,
    )

    # =====================================================
    # DUPLICATE KEY TEST
    # =====================================================

    key_a = governance.duplicate_key(
        memory_a
    )

    key_b = governance.duplicate_key(
        memory_b
    )

    print()
    print("DUPLICATE KEY")
    print("-" * 60)

    print("Memory A key:", key_a)
    print("Memory B key:", key_b)

    assert key_a == key_b

    print("Duplicate key generation: PASSED")

    # =====================================================
    # FIND DUPLICATES
    # =====================================================

    duplicates = governance.find_duplicates(
        [
            memory_a,
            memory_b,
        ]
    )

    print()
    print("DUPLICATE DETECTION")
    print("-" * 60)

    print(
        "Duplicate pairs:",
        len(duplicates)
    )

    assert len(duplicates) == 1

    print("Duplicate detection: PASSED")

    # =====================================================
    # PREFERRED MEMORY
    # =====================================================

    preferred = governance.choose_preferred(
        memory_a,
        memory_b,
    )

    print()
    print("PREFERRED MEMORY")
    print("-" * 60)

    print(
        "Selected version:",
        preferred.version
    )

    print(
        "Selected importance:",
        preferred.importance
    )

    print(
        "Selected confidence:",
        preferred.confidence
    )

    print(
        "Selected access count:",
        preferred.access_count
    )

    assert preferred is memory_b

    print("Preferred memory selection: PASSED")

    # =====================================================
    # DIFFERENT PROJECTS MUST NOT COLLIDE
    # =====================================================

    project_a = Memory(
        category="chapter",
        title="Tower Discovery",
        content="Elira discovered a hidden passage.",
        scope="project",
        project_id="PROJECT_A",
    )

    project_b = Memory(
        category="chapter",
        title="Tower Discovery",
        content="Elira discovered a hidden passage.",
        scope="project",
        project_id="PROJECT_B",
    )

    project_key_a = governance.duplicate_key(
        project_a
    )

    project_key_b = governance.duplicate_key(
        project_b
    )

    print()
    print("PROJECT ISOLATION")
    print("-" * 60)

    print(
        "Project A key:",
        project_key_a
    )

    print(
        "Project B key:",
        project_key_b
    )

    assert project_key_a != project_key_b

    print(
        "Project isolation in deduplication: PASSED"
    )

    # =====================================================
    # PRIVATE MEMORIES MUST NOT COLLIDE
    # =====================================================

    private_a = Memory(
        category="fact",
        title="Private Fact",
        content="Private information.",
        scope="private",
        owner_id="agent_A",
    )

    private_b = Memory(
        category="fact",
        title="Private Fact",
        content="Private information.",
        scope="private",
        owner_id="agent_B",
    )

    private_key_a = governance.duplicate_key(
        private_a
    )

    private_key_b = governance.duplicate_key(
        private_b
    )

    print()
    print("PRIVATE MEMORY ISOLATION")
    print("-" * 60)

    print(
        "Private A key:",
        private_key_a
    )

    print(
        "Private B key:",
        private_key_b
    )

    assert private_key_a != private_key_b

    print(
        "Private isolation in deduplication: PASSED"
    )

    # =====================================================
    # FINAL
    # =====================================================

    print()
    print("=" * 60)
    print("PHASE 2E STATUS: SUCCESS")
    print("=" * 60)


if __name__ == "__main__":

    main()