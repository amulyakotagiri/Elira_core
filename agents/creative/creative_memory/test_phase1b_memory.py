from creative_memory.memory import Memory


print("=" * 60)
print("ELIRA MEMORY PHASE 1B TEST")
print("=" * 60)


# =========================================================
# BACKWARD COMPATIBILITY
# =========================================================

print()
print("BACKWARD COMPATIBILITY TEST")
print("-" * 60)

memory = Memory(
    category="character",
    title="Elira",
    content="Elira is the central protagonist.",
    source="chapter_5",
    importance=8,
    tags=["character", "protagonist"],
)

print("Title:", memory.title)
print("Category:", memory.category)
print("Importance:", memory.importance)

assert memory.title == "Elira"
assert memory.category == "character"
assert memory.importance == 8

print("BACKWARD COMPATIBILITY: PASSED")


# =========================================================
# SCOPE
# =========================================================

print()
print("MEMORY SCOPE TEST")
print("-" * 60)

print("Scope:", memory.scope)

assert memory.scope == "global"

memory.scope = "private"
memory.agent_id = "creative_writer"
memory.owner_id = "creative_writer"

assert memory.scope == "private"
assert memory.agent_id == "creative_writer"
assert memory.owner_id == "creative_writer"

print("PRIVATE MEMORY: PASSED")


# =========================================================
# PROJECT MEMORY
# =========================================================

print()
print("PROJECT MEMORY TEST")
print("-" * 60)

memory.scope = "project"
memory.project_id = "ELIRA_NOVEL"

assert memory.scope == "project"
assert memory.project_id == "ELIRA_NOVEL"

print("PROJECT MEMORY: PASSED")


# =========================================================
# CONFIDENCE
# =========================================================

print()
print("CONFIDENCE TEST")
print("-" * 60)

memory.confidence = 0.92

assert memory.confidence == 0.92

print("Confidence:", memory.confidence)
print("CONFIDENCE: PASSED")


# =========================================================
# PROVENANCE
# =========================================================

print()
print("PROVENANCE TEST")
print("-" * 60)

memory.add_provenance(
    "source_type",
    "chapter"
)

memory.add_provenance(
    "chapter_number",
    5
)

assert memory.provenance["source_type"] == "chapter"
assert memory.provenance["chapter_number"] == 5

print("Provenance:", memory.provenance)
print("PROVENANCE: PASSED")


# =========================================================
# LIFECYCLE
# =========================================================

print()
print("LIFECYCLE TEST")
print("-" * 60)

assert memory.status == "active"
assert memory.is_active()
assert not memory.is_expired()

print("Status:", memory.status)
print("Active:", memory.is_active())

print("LIFECYCLE: PASSED")


# =========================================================
# ACCESS TRACKING
# =========================================================

print()
print("ACCESS TRACKING TEST")
print("-" * 60)

before = memory.access_count

memory.access()

assert memory.access_count == before + 1

print("Access count:", memory.access_count)
print("ACCESS TRACKING: PASSED")


# =========================================================
# SERIALIZATION
# =========================================================

print()
print("SERIALIZATION TEST")
print("-" * 60)

data = memory.to_dict()

required_fields = [
    "category",
    "title",
    "content",
    "importance",
    "scope",
    "agent_id",
    "owner_id",
    "project_id",
    "confidence",
    "provenance",
    "expires_at",
    "decay_rate",
    "status",
    "version",
]

for field in required_fields:

    assert field in data

print("Serialized fields:", len(data))
print("SERIALIZATION: PASSED")


# =========================================================
# FINAL
# =========================================================

print()
print("=" * 60)
print("PHASE 1B MEMORY TEST COMPLETE")
print("=" * 60)

print("BACKWARD COMPATIBILITY: PASSED")
print("SCOPE: PASSED")
print("PROJECT MEMORY: PASSED")
print("CONFIDENCE: PASSED")
print("PROVENANCE: PASSED")
print("LIFECYCLE: PASSED")
print("ACCESS TRACKING: PASSED")
print("SERIALIZATION: PASSED")

print()
print("PHASE 1B STATUS: SUCCESS")
print("=" * 60)
