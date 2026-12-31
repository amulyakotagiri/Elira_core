from creative_memory.memory import Memory
from creative_memory.postgres.postgres_memory import PostgresMemory

store = PostgresMemory()

memory = Memory(
    category="test",
    title="ELIRA PostgreSQL Test",
    content="This memory confirms that ELIRA can store and retrieve memories using PostgreSQL.",
    source="postgres_test",
    importance=8,
    tags=["elira", "postgresql", "test"],
    metadata={"test": True},
    scope="global",
)

print("Initial PostgreSQL memory count:", store.count())

memory_id = store.save(memory)

print("Saved memory ID:", memory_id)
print("Memory count after save:", store.count())

loaded = store.get(memory_id)

if loaded is None:
    raise RuntimeError("Memory retrieval failed.")

print("Retrieved memory:")
print("  ID:", memory_id)
print("  Category:", loaded.category)
print("  Title:", loaded.title)
print("  Content:", loaded.content)
print("  Importance:", loaded.importance)
print("  Tags:", loaded.tags)
print("  Metadata:", loaded.metadata)

if loaded.title != memory.title:
    raise RuntimeError("Retrieved title does not match.")

if loaded.content != memory.content:
    raise RuntimeError("Retrieved content does not match.")

if loaded.tags != memory.tags:
    raise RuntimeError("Retrieved tags do not match.")

if loaded.metadata != memory.metadata:
    raise RuntimeError("Retrieved metadata does not match.")

print("POSTGRES MEMORY TEST: PASSED")

deleted = store.delete(memory_id)

print("Deleted test memory:", deleted)
print("Final PostgreSQL memory count:", store.count())
