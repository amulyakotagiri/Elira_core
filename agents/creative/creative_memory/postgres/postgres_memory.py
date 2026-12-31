from __future__ import annotations

from typing import Optional

import psycopg
from psycopg.types.json import Jsonb

from creative_memory.memory import Memory


class PostgresMemory:
    """
    PostgreSQL-backed canonical memory storage for ELIRA.

    PostgreSQL stores the canonical Memory records.

    This class intentionally provides the database interface required
    by MemoryManager so SQLite can be replaced without changing the
    higher-level memory architecture.
    """

    def __init__(
        self,
        host: str = "localhost",
        port: int = 5432,
        database: str = "elira_memory",
        user: str = "elira",
        password: str = "elira_dev_password",
    ):
        self.connection_string = (
            f"host={host} "
            f"port={port} "
            f"dbname={database} "
            f"user={user} "
            f"password={password}"
        )

    # =========================================================
    # CONNECTION
    # =========================================================

    def _connect(self):
        return psycopg.connect(self.connection_string)

    # =========================================================
    # ROW -> MEMORY
    # =========================================================

    @staticmethod
    def _row_to_memory(row) -> Memory:
        """
        Convert a PostgreSQL memories row into a Memory object.
        """

        memory = Memory(
            category=row[1],
            title=row[2],
            content=row[3],
            source=row[4] or "",
            importance=row[5],
            tags=list(row[6] or []),
            metadata=dict(row[7] or {}),
            created_at=row[8],
            accessed_at=row[9],
            access_count=row[10],
            scope=row[11],
            agent_id=row[12],
            owner_id=row[13],
            project_id=row[14],
            confidence=row[15],
            provenance=dict(row[16] or {}),
            expires_at=row[17],
            decay_rate=row[18],
            status=row[19],
            version=row[20],
        )

        # Memory currently does not require memory_id in its
        # constructor, so attach the PostgreSQL ID dynamically.
        memory.memory_id = int(row[0])

        return memory

    # =========================================================
    # SAVE
    # =========================================================

    def save(self, memory: Memory) -> int:
        """
        Insert a memory and return its PostgreSQL ID.
        """

        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    INSERT INTO memories (
                        category,
                        title,
                        content,
                        source,
                        importance,
                        tags,
                        metadata,
                        created_at,
                        accessed_at,
                        access_count,
                        scope,
                        agent_id,
                        owner_id,
                        project_id,
                        confidence,
                        provenance,
                        expires_at,
                        decay_rate,
                        status,
                        version
                    )
                    VALUES (
                        %s, %s, %s, %s, %s, %s,
                        %s, %s, %s, %s, %s, %s,
                        %s, %s, %s, %s, %s, %s,
                        %s, %s
                    )
                    RETURNING id
                    """,
                    (
                        memory.category,
                        memory.title,
                        memory.content,
                        memory.source,
                        memory.importance,
                        Jsonb(memory.tags),
                        Jsonb(memory.metadata),
                        memory.created_at,
                        memory.accessed_at,
                        memory.access_count,
                        memory.scope,
                        memory.agent_id,
                        memory.owner_id,
                        memory.project_id,
                        memory.confidence,
                        Jsonb(memory.provenance),
                        memory.expires_at,
                        memory.decay_rate,
                        memory.status,
                        memory.version,
                    ),
                )

                memory_id = cur.fetchone()[0]

                return int(memory_id)

    # =========================================================
    # UPDATE
    # =========================================================

    def update(self, memory: Memory) -> int:
        """
        Update an existing memory.

        The PostgreSQL memory ID is taken from creative_memory.memory_id.
        """

        memory_id = getattr(memory, "memory_id", None)

        if memory_id is None:
            raise ValueError(
                "Cannot update memory without memory_id."
            )

        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    UPDATE memories
                    SET
                        category = %s,
                        title = %s,
                        content = %s,
                        source = %s,
                        importance = %s,
                        tags = %s,
                        metadata = %s,
                        created_at = %s,
                        accessed_at = %s,
                        access_count = %s,
                        scope = %s,
                        agent_id = %s,
                        owner_id = %s,
                        project_id = %s,
                        confidence = %s,
                        provenance = %s,
                        expires_at = %s,
                        decay_rate = %s,
                        status = %s,
                        version = %s
                    WHERE id = %s
                    """,
                    (
                        memory.category,
                        memory.title,
                        memory.content,
                        memory.source,
                        memory.importance,
                        Jsonb(memory.tags),
                        Jsonb(memory.metadata),
                        memory.created_at,
                        memory.accessed_at,
                        memory.access_count,
                        memory.scope,
                        memory.agent_id,
                        memory.owner_id,
                        memory.project_id,
                        memory.confidence,
                        Jsonb(memory.provenance),
                        memory.expires_at,
                        memory.decay_rate,
                        memory.status,
                        memory.version,
                        int(memory_id),
                    ),
                )

                if cur.rowcount == 0:
                    return 0

                return int(memory_id)

    # =========================================================
    # GET
    # =========================================================

    def get(self, memory_id: int) -> Optional[Memory]:
        """
        Retrieve a memory by PostgreSQL ID.
        """

        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    SELECT
                        id,
                        category,
                        title,
                        content,
                        source,
                        importance,
                        tags,
                        metadata,
                        created_at,
                        accessed_at,
                        access_count,
                        scope,
                        agent_id,
                        owner_id,
                        project_id,
                        confidence,
                        provenance,
                        expires_at,
                        decay_rate,
                        status,
                        version
                    FROM memories
                    WHERE id = %s
                    """,
                    (int(memory_id),),
                )

                row = cur.fetchone()

                if row is None:
                    return None

                return self._row_to_memory(row)

    # =========================================================
    # ALL MEMORIES
    # =========================================================

    def all(self) -> list[Memory]:
        """
        Return all memories as Memory objects.
        """

        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    SELECT
                        id,
                        category,
                        title,
                        content,
                        source,
                        importance,
                        tags,
                        metadata,
                        created_at,
                        accessed_at,
                        access_count,
                        scope,
                        agent_id,
                        owner_id,
                        project_id,
                        confidence,
                        provenance,
                        expires_at,
                        decay_rate,
                        status,
                        version
                    FROM memories
                    ORDER BY id
                    """
                )

                return [
                    self._row_to_memory(row)
                    for row in cur.fetchall()
                ]

    # =========================================================
    # ALL MEMORIES WITH IDS
    # =========================================================

    def all_with_ids(self) -> list[tuple[int, Memory]]:
        """
        Return all memories as (memory_id, Memory) tuples.
        """

        memories = self.all()

        return [
            (
                int(memory.memory_id),
                memory,
            )
            for memory in memories
        ]

    # =========================================================
    # METADATA SEARCH
    # =========================================================

    def search_metadata(
        self,
        scope=None,
        agent_id=None,
        owner_id=None,
        project_id=None,
        status="active",
        limit=10,
    ) -> list[Memory]:
        """
        Search memories using structured PostgreSQL fields.

        Metadata itself is stored as JSONB. Core access-control and
        lifecycle fields are stored as normal PostgreSQL columns.
        """

        conditions = []
        parameters = []

        if scope is not None:
            conditions.append("scope = %s")
            parameters.append(scope)

        if agent_id is not None:
            conditions.append("agent_id = %s")
            parameters.append(agent_id)

        if owner_id is not None:
            conditions.append("owner_id = %s")
            parameters.append(owner_id)

        if project_id is not None:
            conditions.append("project_id = %s")
            parameters.append(project_id)

        if status is not None:
            conditions.append("status = %s")
            parameters.append(status)

        where_clause = ""

        if conditions:
            where_clause = "WHERE " + " AND ".join(conditions)

        query = f"""
            SELECT
                id,
                category,
                title,
                content,
                source,
                importance,
                tags,
                metadata,
                created_at,
                accessed_at,
                access_count,
                scope,
                agent_id,
                owner_id,
                project_id,
                confidence,
                provenance,
                expires_at,
                decay_rate,
                status,
                version
            FROM memories
            {where_clause}
            ORDER BY importance DESC, created_at DESC
            LIMIT %s
        """

        parameters.append(int(limit))

        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    query,
                    parameters,
                )

                return [
                    self._row_to_memory(row)
                    for row in cur.fetchall()
                ]

    # =========================================================
    # DELETE
    # =========================================================

    def delete(
        self,
        memory_id_or_category,
        title: Optional[str] = None,
    ) -> bool:
        """
        Delete a memory from PostgreSQL.

        Supports both forms used by the existing MemoryManager:

            delete(memory_id)

        and:

            delete(category, title)
        """

        with self._connect() as conn:
            with conn.cursor() as cur:

                # -------------------------------------------------
                # Delete by PostgreSQL ID
                # -------------------------------------------------

                if title is None:

                    cur.execute(
                        """
                        DELETE FROM memories
                        WHERE id = %s
                        """,
                        (
                            int(memory_id_or_category),
                        ),
                    )

                # -------------------------------------------------
                # Delete by category + title
                # -------------------------------------------------

                else:

                    cur.execute(
                        """
                        DELETE FROM memories
                        WHERE category = %s
                          AND title = %s
                        """,
                        (
                            str(memory_id_or_category),
                            str(title),
                        ),
                    )

                return cur.rowcount > 0

    # =========================================================
    # COUNT
    # =========================================================

    def count(self) -> int:
        """
        Return the number of stored memories.
        """

        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    SELECT COUNT(*)
                    FROM memories
                    """
                )

                return int(cur.fetchone()[0])