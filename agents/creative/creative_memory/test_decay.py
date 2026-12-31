from datetime import datetime, timedelta

from creative_memory.memory import Memory
from creative_memory.decay import MemoryDecay


def main():

    print()
    print("=" * 60)
    print("ELIRA MEMORY PHASE 2F")
    print("LIFECYCLE AND DECAY TEST")
    print("=" * 60)

    decay = MemoryDecay()

    # =========================================================
    # NORMAL MEMORY
    # =========================================================

    memory = Memory(
        category="Note",
        title="Normal Memory",
        content="A normal memory.",
        importance=5,
        decay_rate=0.10,
    )

    result = decay.update(
        memory
    )

    print()
    print("NORMAL MEMORY")
    print("-" * 60)
    print(
        "Initial importance:",
        5
    )
    print(
        "Updated importance:",
        result["new_importance"]
    )
    print(
        "Expired:",
        result["expired"]
    )

    assert result["expired"] is False

    print(
        "Normal lifecycle: PASSED"
    )

    # =========================================================
    # FREQUENTLY ACCESSED MEMORY
    # =========================================================

    memory = Memory(
        category="Note",
        title="Frequently Used",
        content="Frequently accessed memory.",
        importance=5,
        access_count=10,
        decay_rate=0.10,
    )

    result = decay.update(
        memory
    )

    print()
    print("FREQUENTLY ACCESSED MEMORY")
    print("-" * 60)
    print(
        "Access count:",
        memory.access_count
    )
    print(
        "Updated importance:",
        result["new_importance"]
    )

    assert (
        result["new_importance"]
        >=
        5
    )

    print(
        "Access protection: PASSED"
    )

    # =========================================================
    # PERMANENT MEMORY
    # =========================================================

    memory = Memory(
        category="Preference",
        title="Writing Style",
        content="Author prefers dark fantasy.",
        importance=8,
        tags=[
            "writing",
            "permanent"
        ],
        decay_rate=0.50,
    )

    memory.accessed_at = (
        datetime.now()
        -
        timedelta(days=90)
    )

    result = decay.update(
        memory
    )

    print()
    print("PERMANENT MEMORY")
    print("-" * 60)
    print(
        "Updated importance:",
        result["new_importance"]
    )
    print(
        "Decay applied:",
        result["decay"]
    )

    assert (
        result["new_importance"]
        >=
        8
    )

    assert (
        result["decay"]
        == 0.0
    )

    print(
        "Permanent protection: PASSED"
    )

    # =========================================================
    # CHAPTER MEMORY
    # =========================================================

    memory = Memory(
        category="Chapter",
        title="Chapter 5",
        content="Elira escaped the tower.",
        importance=8,
        decay_rate=0.50,
    )

    memory.accessed_at = (
        datetime.now()
        -
        timedelta(days=90)
    )

    result = decay.update(
        memory
    )

    print()
    print("CHAPTER MEMORY")
    print("-" * 60)
    print(
        "Updated importance:",
        result["new_importance"]
    )
    print(
        "Decay applied:",
        result["decay"]
    )

    assert (
        result["new_importance"]
        >=
        8
    )

    print(
        "Chapter protection: PASSED"
    )

    # =========================================================
    # EXPIRATION
    # =========================================================

    memory = Memory(
        category="session",
        title="Expired Session Memory",
        content="Temporary session information.",
        importance=5,
        expires_at=(
            datetime.now()
            -
            timedelta(hours=1)
        ),
    )

    result = decay.update(
        memory
    )

    print()
    print("EXPIRATION")
    print("-" * 60)
    print(
        "Expired:",
        result["expired"]
    )
    print(
        "Status:",
        memory.status
    )

    assert result["expired"] is True
    assert memory.status == "expired"

    print(
        "Expiration handling: PASSED"
    )

    # =========================================================
    # BATCH UPDATE
    # =========================================================

    memories = [

        Memory(
            category="Note",
            title="Memory 1",
            content="Test memory 1.",
        ),

        Memory(
            category="Note",
            title="Memory 2",
            content="Test memory 2.",
        ),

        Memory(
            category="Note",
            title="Memory 3",
            content="Test memory 3.",
        ),

    ]

    results = decay.update_all(
        memories
    )

    print()
    print("BATCH UPDATE")
    print("-" * 60)
    print(
        "Memories processed:",
        len(results)
    )

    assert len(results) == 3

    print(
        "Batch lifecycle update: PASSED"
    )

    # =========================================================
    # FINAL
    # =========================================================

    print()
    print("=" * 60)
    print("PHASE 2F STATUS: SUCCESS")
    print("=" * 60)


if __name__ == "__main__":

    main()