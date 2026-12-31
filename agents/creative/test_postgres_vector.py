from creative_memory.memory import Memory
from creative_memory.embeddings import MemoryEmbedder
from creative_memory.postgres.postgres_memory import PostgresMemory
from creative_memory.postgres.postgres_vector import PostgresVectorStore

memory_store = PostgresMemory()
vector_store = PostgresVectorStore()
embedder = MemoryEmbedder()

memory = Memory(
    category="test",
    title="ELIRA Vector Test",
    content="This memory tests PostgreSQL pgvector integration.",
    source="vector_test",
    importance=8,
    tags=["elira", "pgvector", "test"],
    metadata={"test": True},
    scope="global",
)

print("Initial memories:", memory_store.count())
print("Initial embeddings:", vector_store.count())

memory_id = memory_store.save(memory)

print("Saved memory ID:", memory_id)

embedding = embedder.encode(memory.content)

print("Embedding dimension:", len(embedding))

vector_store.save(
    memory_id=memory_id,
    embedding=embedding,
    model="MemoryEmbedder",
)

print("Embedding count after save:", vector_store.count())

loaded_embedding = vector_store.get(memory_id)

if loaded_embedding is None:
    raise RuntimeError("Embedding retrieval failed.")

print("Retrieved vector dimension:", len(loaded_embedding))

if len(loaded_embedding) != 384:
    raise RuntimeError(
        f"Expected 384 dimensions, got {len(loaded_embedding)}."
    )

print("PGVECTOR TEST: PASSED")

deleted_embedding = vector_store.delete(memory_id)
deleted_memory = memory_store.delete(memory_id)

print("Deleted embedding:", deleted_embedding)
print("Deleted memory:", deleted_memory)
print("Final memories:", memory_store.count())
print("Final embeddings:", vector_store.count())
