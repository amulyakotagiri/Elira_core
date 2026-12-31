from datetime import datetime, timedelta

from creative_memory.memory import Memory
from creative_memory.governance import MemoryGovernance


print("=" * 60)
print("ELIRA MEMORY PHASE 2A GOVERNANCE TEST")
print("=" * 60)


governance = MemoryGovernance()


# =========================================================
# GLOBAL ACCESS
# =========================================================

print()
print("GLOBAL ACCESS")
print("-" * 60)

global_memory = Memory(
    category="test",
    title="Global Memory",
    content="Shared ELIRA information.",
    scope="global",
)

assert governance.can_access(
    global_memory
)

print("GLOBAL access: PASSED")


# =========================================================
# PRIVATE ACCESS
# =========================================================

print()
print("PRIVATE ACCESS")
print("-" * 60)

private_memory = Memory(
    category="test",
    title="Private Memory",
    content="Private information.",
    scope="private",
    agent_id="agent_a",
    owner_id="agent_a",
)

assert governance.can_access(
    private_memory,
    agent_id="agent_a",
    owner_id="agent_a",
)

assert not governance.can_access(
    private_memory,
    agent_id="agent_b",
    owner_id="agent_a",
)

print("PRIVATE owner access: PASSED")
print("PRIVATE isolation: PASSED")


# =========================================================
# PROJECT ACCESS
# =========================================================

print()
print("PROJECT ACCESS")
print("-" * 60)

project_memory = Memory(
    category="test",
    title="Project Memory",
    content="Project information.",
    scope="project",
    project_id="ELIRA",
)

assert governance.can_access(
    project_memory,
    project_id="ELIRA",
)

assert not governance.can_access(
    project_memory,
)

print("PROJECT access: PASSED")
print("PROJECT isolation: PASSED")


# =========================================================
# IMPORTANCE
# =========================================================

print()
print("IMPORTANCE")
print("-" * 60)

assert governance.normalize_importance(
    -5
) == 1

assert governance.normalize_importance(
    15
) == 10

assert governance.normalize_importance(
    7
) == 7

print("Importance normalization: PASSED")


# =========================================================
# CONFIDENCE
# =========================================================

print()
print("CONFIDENCE")
print("-" * 60)

assert governance.normalize_confidence(
    -1
) == 0.0

assert governance.normalize_confidence(
    2
) == 1.0

assert governance.normalize_confidence(
    0.85
) == 0.85

print("Confidence normalization: PASSED")


# =========================================================
# EXPIRATION
# =========================================================

print()
print("EXPIRATION")
print("-" * 60)

expired_memory = Memory(
    category="test",
    title="Expired Memory",
    content="Temporary information.",
    scope="session",
    expires_at=(
        datetime.now()
        - timedelta(
            minutes=1
        )
    ),
)

assert expired_memory.is_expired()

assert not governance.is_usable(
    expired_memory
)

print("Expiration handling: PASSED")


# =========================================================
# DEDUPLICATION
# =========================================================

print()
print("DEDUPLICATION")
print("-" * 60)

memory_a = Memory(
    category="character",
    title="Elira",
    content="Elira description A.",
    scope="project",
    project_id="ELIRA",
    confidence=0.80,
    importance=6,
)

memory_b = Memory(
    category="character",
    title="Elira",
    content="Elira description B.",
    scope="project",
    project_id="ELIRA",
    confidence=0.95,
    importance=8,
)

duplicates = governance.find_duplicates(
    [
        memory_a,
        memory_b
    ]
)

assert len(
    duplicates
) == 1

preferred = governance.choose_preferred(
    memory_a,
    memory_b
)

assert preferred is memory_b

print("Duplicate detection: PASSED")
print("Preferred memory selection: PASSED")


# =========================================================
# VALIDATION
# =========================================================

print()
print("MEMORY VALIDATION")
print("-" * 60)

valid_memory = Memory(
    category="chapter",
    title="Chapter 6",
    content="The descent begins.",
    scope="project",
    project_id="ELIRA",
    confidence=0.95,
    importance=8,
)

prepared = governance.govern(
    valid_memory
)

assert prepared.importance == 8
assert prepared.confidence == 0.95
assert prepared.status == "active"

print("Memory validation: PASSED")


# =========================================================
# FINAL
# =========================================================

print()
print("=" * 60)
print("PHASE 2A TEST COMPLETE")
print("=" * 60)

print("GLOBAL ACCESS: PASSED")
print("PRIVATE ACCESS: PASSED")
print("PROJECT ACCESS: PASSED")
print("IMPORTANCE: PASSED")
print("CONFIDENCE: PASSED")
print("EXPIRATION: PASSED")
print("DEDUPLICATION: PASSED")
print("VALIDATION: PASSED")

print()
print("PHASE 2A STATUS: SUCCESS")
print("=" * 60)