from creative_memory.cache import MemoryCache
from creative_memory.working_memory import WorkingMemory
from creative_memory.scope import MemoryScope, can_access


print("=" * 60)
print("ELIRA MEMORY PHASE 1 TEST")
print("=" * 60)


# =========================================================
# CACHE TEST
# =========================================================

print()
print("CACHE TEST")
print("-" * 60)

cache = MemoryCache(
    max_size=10,
    default_ttl=60
)

cache.set(
    "test_query",
    ["memory-1", "memory-2"]
)

cached = cache.get("test_query")

print("Cache value:", cached)
print("Cache size:", cache.size())

assert cached == ["memory-1", "memory-2"]
assert cache.size() == 1

print("CACHE TEST: PASSED")


# =========================================================
# WORKING MEMORY TEST
# =========================================================

print()
print("WORKING MEMORY TEST")
print("-" * 60)

working = WorkingMemory(
    session_id="test-session",
    task_id="test-task",
    agent_id="creative-writer"
)

working.add(
    "Elira entered the ancient ruins.",
    memory_type="scene",
    importance=0.8
)

working.add(
    "The tower contains a hidden passage.",
    memory_type="discovery",
    importance=0.9
)

print("Working memory size:", working.size())
print("Recent items:", working.recent())
print("Context:")
print(working.to_context())

assert working.size() == 2
assert len(working.recent()) == 2

print("WORKING MEMORY TEST: PASSED")


# =========================================================
# SCOPE TEST
# =========================================================

print()
print("MEMORY SCOPE TEST")
print("-" * 60)

assert can_access(
    MemoryScope.GLOBAL.value,
    agent_id="writer"
)

assert can_access(
    MemoryScope.PRIVATE.value,
    agent_id="writer",
    owner_id="writer"
)

assert not can_access(
    MemoryScope.PRIVATE.value,
    agent_id="writer",
    owner_id="critic"
)

assert can_access(
    MemoryScope.PROJECT.value,
    agent_id="writer",
    project_id="elira"
)

assert can_access(
    MemoryScope.SESSION.value
)

print("GLOBAL access: PASSED")
print("PRIVATE access control: PASSED")
print("PROJECT access: PASSED")
print("SESSION access: PASSED")


# =========================================================
# FINAL
# =========================================================

print()
print("=" * 60)
print("PHASE 1A MEMORY TEST COMPLETE")
print("=" * 60)
print("CACHE: PASSED")
print("WORKING MEMORY: PASSED")
print("MEMORY SCOPE: PASSED")
print()
print("PHASE 1A STATUS: SUCCESS")
print("=" * 60)
