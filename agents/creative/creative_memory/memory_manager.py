from creative_memory.short_term_memory import ShortTermMemory
from creative_memory.long_term_memory import LongTermMemory

from creative_memory.retrieval import MemoryRetriever
from creative_memory.ranking import MemoryRanker

from creative_memory.embeddings import MemoryEmbedder
from creative_memory.postgres.postgres_memory import PostgresMemory
from creative_memory.postgres.postgres_vector import PostgresVectorStore
from creative_memory.postgres.postgres_graph import PostgresGraphStore
from creative_memory.cache import MemoryCache
from creative_memory.working_memory import WorkingMemory

from creative_memory.governance import MemoryGovernance


class MemoryManager:
    """
    Central Memory Manager for ELIRA.

    Architecture:

        Governance
             |
        +----+----------------------+
        |                           |
        v                           v
      Fast Memory              Persistent Memory
        |                           |
     +--+--+                    +---+---+
     |     |                    |       |
   Cache Working              PostgreSQL   pgvector   AGE
          Memory

    Governance is applied before memory enters
    persistent storage and before memory is returned
    to an agent.
    """

    # =========================================================
    # INITIALIZATION
    # =========================================================

    def __init__(
        self
    ):

        # =====================================================
        # GOVERNANCE
        # =====================================================

        self.governance = MemoryGovernance()

        # =====================================================
        # MEMORY RELATIONSHIPS
        # =====================================================


        # =====================================================
        # FAST MEMORY
        # =====================================================

        self.cache = MemoryCache(
            max_size=100
        )

        self.working = WorkingMemory(
            session_id="default"
        )

        # =====================================================
        # EXISTING MEMORY LAYERS
        # =====================================================

        self.short = ShortTermMemory()

        self.long = LongTermMemory()

        # =====================================================
        # RETRIEVAL
        # =====================================================

        self.retriever = MemoryRetriever()

        self.ranker = MemoryRanker()

        # =====================================================
        # POSTGRES
        # =====================================================

        # =====================================================
        # ELIRA POSTGRESQL MEMORY ARCHITECTURE
        # =====================================================

        # Canonical PostgreSQL memory backend
        self.postgres = PostgresMemory()

        # MemoryManager compatibility alias
        self.postgres_graph_store = PostgresGraphStore()
        self.relationships = self.postgres_graph_store
        self.database = self.postgres

        # PostgreSQL + pgvector backend
        self.postgres_vector_store = PostgresVectorStore()

        # PostgreSQL + Apache AGE graph backend

        # Active vector backend
        self.vector_store = self.postgres_vector_store
        # =====================================================
        # EMBEDDINGS
        # =====================================================

        self.embedder = MemoryEmbedder()

        # =====================================================
        # PGVECTOR
        # =====================================================

        # =====================================================
        # PGVECTOR ACTIVE VECTOR STORAGE
        # =====================================================

        # =====================================================
        # NEW POSTGRESQL MEMORY ARCHITECTURE
        # =====================================================

        # =====================================================
        # NEW POSTGRESQL MEMORY ARCHITECTURE
        # =====================================================

        # =====================================================
        # ACTIVE VECTOR BACKEND
        # =====================================================
        # =====================================================
        # LOAD PERSISTENT MEMORY
        # =====================================================

        self._load_persistent_memories()

        # =====================================================
        # SYNC VECTOR STORE
        # =====================================================

        self._sync_vector_store()

    # =========================================================
    # CACHE
    # =========================================================

    def _cache_key(
        self,
        memory
    ):

        return (
            memory.category,
            memory.title
        )

    def _cache_memory(
        self,
        memory
    ):

        try:

            self.cache.set(
                self._cache_key(memory),
                memory
            )

        except Exception:

            pass

    def _get_cached_memory(
        self,
        category,
        title
    ):

        try:

            return self.cache.get(
                (
                    category,
                    title
                )
            )

        except Exception:

            return None

    # =========================================================
    # WORKING MEMORY
    # =========================================================

    def _add_working_memory(
        self,
        memory
    ):

        try:

            self.working.add(
                memory
            )

        except Exception:

            pass

    # =========================================================
    # LOAD DATABASE
    # =========================================================

    def _load_persistent_memories(
        self
    ):

        memories = self.database.all()

        existing = {

            (
                memory.category,
                memory.title
            )

            for memory in self.long.all()
        }

        for memory in memories:

            if not self.governance.is_usable(
                memory
            ):

                continue

            key = (
                memory.category,
                memory.title
            )

            if key not in existing:

                self.long.add(
                    memory
                )

    # =========================================================
    # MEMORY TEXT
    # =========================================================

    @staticmethod
    def _memory_text(
        memory
    ):

        return " ".join(
            [
                memory.category,
                memory.title,
                memory.content,
                " ".join(memory.tags)
            ]
        )

    # =========================================================
    # SYNC VECTOR STORE
    # =========================================================

    def _sync_vector_store(
        self
    ):
        """
        Synchronize PostgreSQL memories with pgvector.

        PostgreSQL is the canonical memory store and pgvector
        stores semantic embeddings.
        """

        memories = self.database.all_with_ids()

        for memory_id, memory in memories:

            if not self.governance.is_usable(
                memory
            ):
                continue

            text = self._memory_text(
                memory
            )

            embedding = self.embedder.encode(
                text
            )

            self.vector_store.add(
                memory_id,
                embedding,
                metadata={
                    "category": memory.category,
                    "title": memory.title
                }
            )
    # =========================================================
    # ADD SHORT-TERM
    # =========================================================

    def add_short(
        self,
        memory
    ):

        memory = self.governance.govern(
            memory
        )

        self.short.add(
            memory
        )

        self._add_working_memory(
            memory
        )

        self._cache_memory(
            memory
        )

        return memory

    # =========================================================
    # ADD WORKING MEMORY
    # =========================================================

    def add_working(
        self,
        memory
    ):

        memory = self.governance.govern(
            memory
        )

        self._add_working_memory(
            memory
        )

        self._cache_memory(
            memory
        )

        return memory

    # =========================================================
    # CHAPTER GRAPH SEQUENCE
    # =========================================================

    def _link_chapter_sequence(
        self,
        chapter_number,
        memory_id,
        project=None
    ):
        """
        Ensure the current chapter is linked to the
        immediately previous chapter in the AGE graph.

        Example:
            Chapter 6 -> Chapter 7

        The graph store is authoritative for relationships.
        This method is safe to call repeatedly because the
        graph backend upserts the relationship.
        """

        try:
            chapter_number = int(chapter_number)
            memory_id = int(memory_id)
        except (TypeError, ValueError):
            return False

        if chapter_number <= 1:
            return False

        previous_title = f"Chapter {chapter_number - 1}"
        previous_id = None

        try:
            for stored_id, memory in self.database.all_with_ids():
                if (
                    memory.category == "Chapter"
                    and memory.title == previous_title
                ):
                    previous_project = getattr(
                        memory,
                        "project_id",
                        None
                    )

                    if project is not None and previous_project not in (
                        None,
                        project
                    ):
                        continue

                    previous_id = int(stored_id)
                    break
        except Exception:
            return False

        if previous_id is None or previous_id == memory_id:
            return False

        try:
            self.postgres_graph_store.add_memory_node(
                previous_id,
                title=previous_title,
                category="Chapter"
            )

            self.postgres_graph_store.add_memory_node(
                memory_id,
                title=f"Chapter {chapter_number}",
                category="Chapter"
            )

            self.postgres_graph_store.add_relationship(
                previous_id,
                memory_id,
                "FOLLOWS",
                1.0,
                {
                    "project": project,
                    "chapter": chapter_number
                }
            )

            return True

        except Exception as exc:
            print(
                f"⚠ Chapter graph link failed: {exc}"
            )
            return False

    # =========================================================
    # ADD LONG-TERM MEMORY
    # =========================================================

    def add_long(
        self,
        memory
    ):

        # -----------------------------------------------------
        # GOVERNANCE
        # -----------------------------------------------------

        memory = self.governance.govern(
            memory
        )

        # -----------------------------------------------------
        # SAVE TO POSTGRESQL
        # -----------------------------------------------------

        memory_id = self.database.save(
            memory
        )

        memory.memory_id = memory_id

        # -----------------------------------------------------
        # APACHE AGE MEMORY NODE
        # -----------------------------------------------------

        self.postgres_graph_store.add_memory_node(
            memory_id,
            title=memory.title,
            category=memory.category
        )

        # -----------------------------------------------------
        # CHAPTER SEQUENCE GRAPH
        # -----------------------------------------------------

        if memory.category == "Chapter":
            chapter_number = getattr(
                memory,
                "metadata",
                {}
            ).get(
                "chapter"
            )

            if chapter_number is None:
                try:
                    chapter_number = int(
                        str(memory.title).split()[-1]
                    )
                except (ValueError, IndexError):
                    chapter_number = None

            if chapter_number is not None:
                self._link_chapter_sequence(
                    chapter_number,
                    memory_id,
                    project=getattr(
                        memory,
                        "project_id",
                        None
                    )
                )

        # -----------------------------------------------------
        # UPDATE LONG-TERM MEMORY
        # -----------------------------------------------------

        existing_memory = None

        for item in self.long.all():

            if (
                item.category == memory.category
                and
                item.title == memory.title
            ):

                existing_memory = item

                break

        if existing_memory:

            existing_memory.content = (
                memory.content
            )

            existing_memory.source = (
                memory.source
            )

            existing_memory.importance = (
                memory.importance
            )

            existing_memory.tags = (
                memory.tags
            )

            existing_memory.metadata = (
                memory.metadata
            )

            existing_memory.memory_id = (
                memory_id
            )

            for attribute in (

                "scope",
                "agent_id",
                "owner_id",
                "project_id",
                "confidence",
                "provenance",
                "expires_at",
                "decay_rate",
                "status",
                "version"

            ):

                if hasattr(
                    memory,
                    attribute
                ):

                    setattr(
                        existing_memory,
                        attribute,
                        getattr(
                            memory,
                            attribute
                        )
                    )

        else:

            self.long.add(
                memory
            )

        # -----------------------------------------------------
        # EMBEDDING
        # -----------------------------------------------------

        embedding = self.embedder.encode(
            self._memory_text(
                memory
            )
        )

        # -----------------------------------------------------
        # PGVECTOR
        # -----------------------------------------------------

        self.vector_store.add(

            memory_id,

            embedding,

            metadata={
                "category": memory.category,
                "title": memory.title
            }
        )

        # -----------------------------------------------------
        # FAST MEMORY
        # -----------------------------------------------------

        self._cache_memory(
            memory
        )

        self._add_working_memory(
            memory
        )

        return memory

    # =========================================================
    # ACCESS CHECK
    # =========================================================

    def _accessible(
        self,
        memory,
        *,
        agent_id=None,
        owner_id=None,
        project_id=None
    ):
        """
        Check whether a memory can be used.

        Project-scoped memories are accessible when no
        specific project/agent/owner restriction was supplied.
        Explicit restrictions are still enforced by governance.
        """

        # -----------------------------------------------------
        # BASIC USABILITY
        # -----------------------------------------------------

        if not self.governance.is_usable(memory):
            return False

        # -----------------------------------------------------
        # PROJECT MEMORY
        # -----------------------------------------------------

        memory_project = getattr(
            memory,
            "project_id",
            None
        )

        memory_scope = getattr(
            memory,
            "scope",
            None
        )

        # Chapter memories are project-scoped.
        # When the caller has not supplied a project filter,
        # allow them to be retrieved.
        if (
            memory_scope == "project"
            and memory_project is not None
            and project_id is None
            and agent_id is None
            and owner_id is None
        ):
            return True

        # -----------------------------------------------------
        # GOVERNANCE ACCESS CHECK
        # -----------------------------------------------------

        return self.governance.can_access(
            memory,
            agent_id=agent_id,
            owner_id=owner_id,
            project_id=project_id
        )

    # =========================================================
    # BASIC RETRIEVAL
    # =========================================================

    def retrieve(
        self,
        query,
        limit=10,
        *,
        agent_id=None,
        owner_id=None,
        project_id=None
    ):

        memories = self.retriever.retrieve(

            self.short,

            self.long,

            query
        )

        memories = [
            memory
            for memory in memories
            if self._accessible(
                memory,
                agent_id=agent_id,
                owner_id=owner_id,
                project_id=project_id
            )
        ]

        ranked = self.ranker.rank(

            memories,

            query
        )

        for memory in ranked:

            memory.access()

            self._cache_memory(
                memory
            )

            self._add_working_memory(
                memory
            )

        return ranked[:limit]

    # =========================================================
    # SEMANTIC RETRIEVAL
    # =========================================================

    def semantic_retrieve(
        self,
        query,
        limit=5,
        *,
        agent_id=None,
        owner_id=None,
        project_id=None
    ):

        query_embedding = self.embedder.encode(
            query
        )

        vector_results = self.vector_store.search(

            query_embedding,

            limit
        )

        results = []

        for result in vector_results:

            memory_id = result[
                "memory_id"
            ]

            score = result[
                "score"
            ]

            memory = self._get_memory_by_id(
                memory_id
            )

            if memory is None:

                continue

            if not self._accessible(

                memory,

                agent_id=agent_id,

                owner_id=owner_id,

                project_id=project_id

            ):

                continue

            memory.access()

            self._cache_memory(
                memory
            )

            self._add_working_memory(
                memory
            )

            results.append(
                (
                    memory,
                    score
                )
            )

        return results

    # =========================================================
    # HYBRID RETRIEVAL
    # =========================================================

    def hybrid_retrieve(
        self,
        query,
        limit=5,
        *,
        agent_id=None,
        owner_id=None,
        project_id=None
    ):
        """
        ELIRA hybrid retrieval.

        Retrieval sources:

            1. Semantic / pgvector
            2. Keyword retrieval
            3. Structured metadata retrieval

        Then:

            candidate fusion
            governance filtering
            lifecycle filtering
            reranking
            cache
            working memory
        """

        # =====================================================
        # SEMANTIC RETRIEVAL
        # =====================================================

        semantic_results = self.semantic_retrieve(
            query,
            limit,
            agent_id=agent_id,
            owner_id=owner_id,
            project_id=project_id
        )

        # =====================================================
        # KEYWORD RETRIEVAL
        # =====================================================

        keyword_results = self.retrieve(
            query,
            limit,
            agent_id=agent_id,
            owner_id=owner_id,
            project_id=project_id
        )

        # =====================================================
        # METADATA RETRIEVAL
        # =====================================================

        metadata_results = []

        try:

            metadata_results = (
                self.database.search_metadata(
                    scope=None,
                    agent_id=agent_id,
                    owner_id=owner_id,
                    project_id=project_id,
                    status="active",
                    limit=max(
                        limit * 3,
                        10
                    )
                )
            )

        except Exception:

            metadata_results = []

        # =====================================================
        # CANDIDATE FUSION
        # =====================================================

        combined = {}

        def memory_key(memory):

            return (
                memory.category,
                memory.title,
                getattr(
                    memory,
                    "scope",
                    "global"
                ),
                getattr(
                    memory,
                    "agent_id",
                    None
                ),
                getattr(
                    memory,
                    "owner_id",
                    None
                ),
                getattr(
                    memory,
                    "project_id",
                    None
                ),
            )

        # -----------------------------------------------------
        # SEMANTIC
        # -----------------------------------------------------

        for memory, score in semantic_results:

            combined[
                memory_key(memory)
            ] = {

                "memory": memory,

                "semantic_score": float(
                    score
                ),

                "keyword_score": 0.0,

                "metadata_score": 0.0
            }

        # -----------------------------------------------------
        # KEYWORD
        # -----------------------------------------------------

        for memory in keyword_results:

            key = memory_key(
                memory
            )

            try:

                keyword_score = (
                    self.retriever.keyword_score(
                        memory,
                        query
                    )
                )

            except Exception:

                keyword_score = 0.0

            if key not in combined:

                combined[key] = {

                    "memory": memory,

                    "semantic_score": 0.0,

                    "keyword_score": float(
                        keyword_score
                    ),

                    "metadata_score": 0.0
                }

            else:

                combined[key][
                    "keyword_score"
                ] = max(
                    combined[key][
                        "keyword_score"
                    ],
                    float(
                        keyword_score
                    )
                )

        # -----------------------------------------------------
        # METADATA
        # -----------------------------------------------------

        query_words = set()

        if query:

            query_words = {
                word.lower().strip(
                    ".,!?;:()[]{}\"'"
                )
                for word in query.split()
                if len(
                    word.strip(
                        ".,!?;:()[]{}\"'"
                    )
                ) > 2
            }

        for memory in metadata_results:

            key = memory_key(
                memory
            )

            searchable = " ".join(
                [
                    str(
                        memory.category
                    ),
                    str(
                        memory.title
                    ),
                    " ".join(
                        memory.tags
                    ),
                    str(
                        getattr(
                            memory,
                            "metadata",
                            {}
                        )
                    ),
                    str(
                        getattr(
                            memory,
                            "project_id",
                            ""
                        )
                    )
                ]
            ).lower()

            matches = sum(
                1
                for word in query_words
                if word in searchable
            )

            if query_words:

                metadata_score = min(
                    1.0,
                    matches
                    /
                    len(query_words)
                )

            else:

                metadata_score = 0.0

            # Metadata-only candidates are still
            # allowed into the fusion stage when
            # their structured attributes are valid.

            if key not in combined:

                combined[key] = {

                    "memory": memory,

                    "semantic_score": 0.0,

                    "keyword_score": 0.0,

                    "metadata_score": float(
                        metadata_score
                    )
                }

            else:

                combined[key][
                    "metadata_score"
                ] = max(
                    combined[key][
                        "metadata_score"
                    ],
                    float(
                        metadata_score
                    )
                )

        # =====================================================
        # GOVERNANCE + LIFECYCLE
        # =====================================================

        candidates = []

        for item in combined.values():

            memory = item[
                "memory"
            ]

            if not self._accessible(
                memory,
                agent_id=agent_id,
                owner_id=owner_id,
                project_id=project_id
            ):
                continue

            if hasattr(
                memory,
                "is_active"
            ):

                try:

                    if not memory.is_active():
                        continue

                except Exception:

                    pass

            if self.governance is not None:

                try:

                    usable = (
                        self.governance.is_usable(
                            memory,
                            agent_id=agent_id,
                            owner_id=owner_id,
                            project_id=project_id
                        )
                    )

                    if not usable:
                        continue

                except TypeError:

                    try:

                        if not self.governance.is_usable(
                            memory
                        ):
                            continue

                    except Exception:

                        pass

                except Exception:

                    pass

            candidates.append(
                item
            )

        # =====================================================
        # HYBRID SCORE
        # =====================================================

        scored = []

        for item in candidates:

            memory = item[
                "memory"
            ]

            semantic_score = item[
                "semantic_score"
            ]

            keyword_score = item[
                "keyword_score"
            ]

            metadata_score = item[
                "metadata_score"
            ]

            importance_score = min(
                1.0,
                max(
                    0.0,
                    float(
                        getattr(
                            memory,
                            "importance",
                            0
                        )
                    )
                    / 10.0
                )
            )

            confidence_score = min(
                1.0,
                max(
                    0.0,
                    float(
                        getattr(
                            memory,
                            "confidence",
                            1.0
                        )
                    )
                )
            )

            final_score = (

                semantic_score * 0.45

                +

                keyword_score * 0.20

                +

                metadata_score * 0.15

                +

                importance_score * 0.10

                +

                confidence_score * 0.10
            )

            scored.append(
                (
                    memory,
                    final_score
                )
            )

        # =====================================================
        # RANK
        # =====================================================

        scored.sort(
            key=lambda item: item[1],
            reverse=True
        )

        final_results = (
            scored[:limit]
        )

        # =====================================================
        # CACHE + WORKING MEMORY
        # =====================================================

        for memory, score in final_results:

            try:

                memory.access()

            except Exception:

                pass

            self._cache_memory(
                memory
            )

            self._add_working_memory(
                memory
            )

        return final_results



    # =========================================================
    # FIND BY ID
    # =========================================================

    def _get_memory_by_id(
        self,
        memory_id
    ):

        for memory in self.long.all():

            if getattr(
                memory,
                "memory_id",
                None
            ) == memory_id:

                return memory

        for stored_id, memory in (
            self.database.all_with_ids()
        ):

            if stored_id == memory_id:

                return memory

        return None

    # =========================================================
    # GET MEMORY
    # =========================================================

    def get_memory(
        self,
        category,
        title,
        *,
        agent_id=None,
        owner_id=None,
        project_id=None
    ):
        """
        Retrieve a memory by category and title.

        Uses the in-memory long-term store first and then
        falls back to PostgreSQL so persisted memories can
        still be retrieved after restarting the application.
        """

        # -----------------------------------------------------
        # CACHE
        # -----------------------------------------------------

        cached = self._get_cached_memory(
            category,
            title
        )

        if cached is not None:

            if self._accessible(
                cached,
                agent_id=agent_id,
                owner_id=owner_id,
                project_id=project_id
            ):

                cached.access()

                return cached

        # -----------------------------------------------------
        # LONG-TERM MEMORY
        # -----------------------------------------------------

        for memory in self.long.all():

            if (
                memory.category == category
                and
                memory.title == title
            ):

                if self._accessible(
                    memory,
                    agent_id=agent_id,
                    owner_id=owner_id,
                    project_id=project_id
                ):

                    memory.access()

                    self._cache_memory(
                        memory
                    )

                    return memory

        # -----------------------------------------------------
        # POSTGRESQL FALLBACK
        # -----------------------------------------------------

        try:

            memories = self.database.all()

            for memory in memories:

                if (
                    memory.category == category
                    and
                    memory.title == title
                ):

                    if not self._accessible(
                        memory,
                        agent_id=agent_id,
                        owner_id=owner_id,
                        project_id=project_id
                    ):

                        continue

                    memory.access()

                    # Make sure the memory is available
                    # in the long-term store as well.
                    existing = None

                    for item in self.long.all():

                        if (
                            item.memory_id
                            == memory.memory_id
                        ):

                            existing = item

                            break

                    if existing is None:

                        self.long.add(
                            memory
                        )

                    self._cache_memory(
                        memory
                    )

                    return memory

        except Exception as exc:

            print(
                f"⚠ PostgreSQL memory lookup failed: {exc}"
            )

        return None

    # =========================================================
    # CHAPTER MEMORY
    # =========================================================


    # =========================================================
    # DELETE MEMORY
    # =========================================================

    # =========================================================
    # DELETE MEMORY
    # =========================================================

    # =========================================================
    # DELETE MEMORY
    # =========================================================

    def delete_memory(
        self,
        category,
        title,
        *,
        agent_id=None,
        owner_id=None,
        project_id=None,
        permanent=True
    ):
        """
        Permanently delete a memory from every memory layer.

        Deletion is intentionally different from retrieval:

        - active memories can be deleted
        - archived memories can be deleted
        - expired memories can be deleted

        Governance scope is still enforced.
        """

        from creative_memory.scope import can_access

        target = None
        memory_id = None

        # -----------------------------------------------------
        # FIND IN LONG-TERM MEMORY
        # -----------------------------------------------------

        for memory in self.long.all():

            if (
                memory.category == category
                and
                memory.title == title
            ):

                if can_access(
                    getattr(
                        memory,
                        "scope",
                        "global"
                    ),
                    agent_id=agent_id,
                    owner_id=owner_id,
                    project_id=project_id
                ):

                    target = memory

                    memory_id = getattr(
                        memory,
                        "memory_id",
                        None
                    )

                    break

        # -----------------------------------------------------
        # FIND DIRECTLY IN POSTGRESQL
        # -----------------------------------------------------

        if target is None:

            for stored_id, memory in (
                self.database.all_with_ids()
            ):

                if (
                    memory.category == category
                    and
                    memory.title == title
                ):

                    if can_access(
                        getattr(
                            memory,
                            "scope",
                            "global"
                        ),
                        agent_id=agent_id,
                        owner_id=owner_id,
                        project_id=project_id
                    ):

                        target = memory

                        memory_id = stored_id

                        break

        # -----------------------------------------------------
        # NOT FOUND / NOT AUTHORIZED
        # -----------------------------------------------------

        if target is None:

            return False

        # -----------------------------------------------------
        # POSTGRESQL
        # -----------------------------------------------------

        self.database.delete(
            target.category,
            target.title
        )

        # -----------------------------------------------------
        # APACHE AGE
        # -----------------------------------------------------

        if memory_id is not None:

            try:

                self.postgres_graph_store.delete_memory_node(
                    int(memory_id)
                )

            except Exception:

                pass

        # -----------------------------------------------------
        # PGVECTOR
        # -----------------------------------------------------

        if memory_id is not None:

            try:

                self.vector_store.remove(
                    int(memory_id)
                )

            except Exception:

                pass

        # -----------------------------------------------------
        # CACHE
        # -----------------------------------------------------

        try:

            self.cache.delete(
                self._cache_key(
                    target
                )
            )

        except Exception:

            pass

        # -----------------------------------------------------
        # WORKING MEMORY
        # -----------------------------------------------------

        try:

            self.working.remove(
                target
            )

        except Exception:

            pass

        # -----------------------------------------------------
        # LONG-TERM MEMORY
        # -----------------------------------------------------

        try:

            self.long.remove(
                target
            )

        except Exception:

            pass

        return True

    def expire_memory(
        self,
        category,
        title,
        *,
        agent_id=None,
        owner_id=None,
        project_id=None
    ):
        """
        Mark a memory as expired without permanently deleting it.
        """

        target = None

        for memory in self.long.all():

            if (
                memory.category == category
                and
                memory.title == title
            ):

                if self._accessible(
                    memory,
                    agent_id=agent_id,
                    owner_id=owner_id,
                    project_id=project_id
                ):

                    target = memory
                    break

        if target is None:
            return False

        target.status = "expired"

        try:

            self.database.update(
                target
            )

        except Exception:
            pass

        # Expired memories should not remain in
        # active retrieval layers.

        memory_id = getattr(
            target,
            "memory_id",
            None
        )

        if memory_id is not None:

            try:
                self.vector_store.remove(
                    memory_id
                )
            except Exception:
                pass

        try:

            self.cache.delete(
                self._cache_key(
                    target.category,
                    target.title
                )
            )

        except Exception:
            pass

        try:

            self.working.remove(
                target
            )

        except Exception:
            pass

        return True

    # =========================================================
    # CLEANUP EXPIRED MEMORIES
    # =========================================================

    def cleanup_expired(self):
        """
        Find expired memories and remove them from active
        retrieval layers while preserving the PostgreSQL record.

        PostgreSQL remains the source of truth.
        """

        expired = []

        for memory in self.long.all():

            try:

                if memory.is_expired():

                    expired.append(
                        memory
                    )

            except Exception:

                continue

        for memory in expired:

            memory_id = getattr(
                memory,
                "memory_id",
                None
            )

            try:

                self.database.update(
                    memory
                )

            except Exception:
                pass

            if memory_id is not None:

                try:
                    self.vector_store.remove(
                        memory_id
                    )
                except Exception:
                    pass

            try:

                self.cache.delete(
                    self._cache_key(
                        memory.category,
                        memory.title
                    )
                )

            except Exception:
                pass

            try:

                self.working.remove(
                    memory
                )

            except Exception:
                pass

        return len(expired)

    # =========================================================
    # ARCHIVE MEMORY
    # =========================================================

    def archive_memory(
        self,
        category,
        title,
        *,
        agent_id=None,
        owner_id=None,
        project_id=None
    ):
        """
        Archive a memory while preserving its PostgreSQL record.
        """

        target = None

        for memory in self.long.all():

            if (
                memory.category == category
                and
                memory.title == title
            ):

                if self._accessible(
                    memory,
                    agent_id=agent_id,
                    owner_id=owner_id,
                    project_id=project_id
                ):

                    target = memory
                    break

        if target is None:
            return False

        target.status = "archived"

        try:

            self.database.update(
                target
            )

        except Exception:
            pass

        memory_id = getattr(
            target,
            "memory_id",
            None
        )

        if memory_id is not None:

            try:
                self.vector_store.remove(
                    memory_id
                )
            except Exception:
                pass

        try:

            self.cache.delete(
                self._cache_key(
                    target.category,
                    target.title
                )
            )

        except Exception:
            pass

        try:

            self.working.remove(
                target
            )

        except Exception:
            pass

        return True

    # =========================================================
    # MEMORY RELATIONSHIPS
    # =========================================================

    def add_relationship(
        self,
        source_memory_id,
        target_memory_id,
        relationship_type,
        strength=1.0,
        metadata=None
    ):
        """
        Create or update a relationship between two memories.
        """

        return self.relationships.add(
            int(source_memory_id),
            int(target_memory_id),
            relationship_type,
            strength,
            metadata
        )

    # =========================================================
    # GET RELATED MEMORIES
    # =========================================================

    def get_relationships(
        self,
        memory_id,
        relationship_type=None,
        direction="both"
    ):
        """
        Return relationships connected to a memory.
        """

        return self.relationships.related_to(
            int(memory_id),
            relationship_type,
            direction
        )

    # =========================================================
    # REMOVE RELATIONSHIP
    # =========================================================

    def remove_relationship(
        self,
        source_memory_id,
        target_memory_id,
        relationship_type=None
    ):
        """
        Remove a relationship between two memories.
        """

        return self.relationships.remove(
            int(source_memory_id),
            int(target_memory_id),
            relationship_type
        )

   # =========================================================
    # RELATED MEMORY IDS
    # =========================================================

    def related_memory_ids(
        self,
        memory_id,
        relationship_type=None,
        direction="both"
    ):
        """
        Return memory IDs related to the given memory.

        direction:
            "both"   -> incoming + outgoing relationships
            "out"    -> relationships where memory_id is the source
            "in"     -> relationships where memory_id is the target

        For chapter sequence:
            Chapter 10 --FOLLOWS--> Chapter 11

        Therefore:
            related_memory_ids(Chapter10, "FOLLOWS", "out")
                -> Chapter 11

            related_memory_ids(Chapter11, "FOLLOWS", "out")
                -> Chapter 12

            related_memory_ids(Chapter12, "FOLLOWS", "out")
                -> []
        """

        relationships = self.get_relationships(
            memory_id,
            relationship_type,
            direction
        )

        memory_id = int(memory_id)

        results = []

        for relationship in relationships:

            source_id = int(
                relationship.source_id
            )

            target_id = int(
                relationship.target_id
            )

            # -------------------------------------------------
            # OUTGOING
            # -------------------------------------------------

            if direction == "out":

                if source_id != memory_id:
                    continue

                related_id = target_id

            # -------------------------------------------------
            # INCOMING
            # -------------------------------------------------

            elif direction == "in":

                if target_id != memory_id:
                    continue

                related_id = source_id

            # -------------------------------------------------
            # BOTH
            # -------------------------------------------------

            else:

                if source_id == memory_id:

                    related_id = target_id

                elif target_id == memory_id:

                    related_id = source_id

                else:

                    continue

            if related_id not in results:

                results.append(
                    related_id
                )

        return results

    def update_chapter_memory(
        self,
        chapter_number,
        content,
        project="ELIRA Novel"
    ):

        memory_title = (
            f"Chapter {chapter_number}"
        )

        for memory in self.long.all():

            if (
                memory.category == "Chapter"
                and
                memory.title == memory_title
            ):

                memory.content = content

                memory.access()

                memory.metadata[
                    "project"
                ] = project

                memory.metadata[
                    "chapter"
                ] = chapter_number

                memory.project_id = project

                memory.scope = "project"

                memory_id = self.database.update(
                    memory
                )

                memory.memory_id = memory_id

                embedding = self.embedder.encode(
                    self._memory_text(
                        memory
                    )
                )

                self.vector_store.add(

                    memory_id,

                    embedding,

                    metadata={
                        "category": memory.category,
                        "title": memory.title
                    }
                )

                # -------------------------------------------------
                # CHAPTER SEQUENCE GRAPH
                # -------------------------------------------------

                try:
                    self.postgres_graph_store.add_memory_node(
                    memory_id,
                    title=memory.title,
                    category=memory.category
                    )
                except Exception as e:
                    print(f"[WARN] Graph store skipped: {e}")

                self._link_chapter_sequence(
                    chapter_number,
                    memory_id,
                    project=project
                )

                self._cache_memory(
                    memory
                )

                self._add_working_memory(
                    memory
                )

                return memory

        # -----------------------------------------------------
        # CREATE
        # -----------------------------------------------------

        from creative_memory.memory import Memory

        memory = Memory(

            category="Chapter",

            title=memory_title,

            content=content,

            source="Generated Chapter",

            importance=8,

            tags=[
                f"chapter-{chapter_number}",
                "story",
                "generated"
            ],

            metadata={
                "project": project,
                "chapter": chapter_number
            },

            scope="project" if project else "global",

            project_id=project or None,

            confidence=1.0,

            status="active",

            version=1
        )

        return self.add_long(
            memory
        )
