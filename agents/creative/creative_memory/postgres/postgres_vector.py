from __future__ import annotations

from typing import Optional

import psycopg


class PostgresVectorStore:
    """
    PostgreSQL + pgvector storage for ELIRA memory embeddings.

    This class intentionally follows the interface expected by
    MemoryManager's existing vector layer:

        add()
        search()
        remove()
        delete()
        get()
        count()

    PostgreSQL + pgvector is the active vector backend.
    The PostgreSQL vector backend is now the canonical semantic store after the
    migration switch.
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

        self.dimension = 384

    # =========================================================
    # CONNECTION
    # =========================================================

    def _connect(self):
        return psycopg.connect(self.connection_string)

    # =========================================================
    # VECTOR CONVERSION
    # =========================================================

    @staticmethod
    def _vector_literal(embedding) -> str:
        """
        Convert an embedding sequence into pgvector text format.
        """

        values = [float(value) for value in embedding]

        if len(values) != 384:
            raise ValueError(
                f"Expected 384-dimensional embedding, "
                f"got {len(values)} dimensions."
            )

        return "[" + ",".join(str(value) for value in values) + "]"

    # =========================================================
    # ADD / SAVE
    # =========================================================

    def add(
        self,
        memory_id: int,
        embedding,
        metadata: Optional[dict] = None,
        model: Optional[str] = None,
    ) -> None:
        """
        Insert or replace an embedding.

        Compatible with the existing MemoryManager interface.
        """

        vector = self._vector_literal(embedding)

        if model is None and metadata:
            model = metadata.get("model")

        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    INSERT INTO memory_embeddings (
                        memory_id,
                        embedding,
                        model
                    )
                    VALUES (
                        %s,
                        %s::vector,
                        %s
                    )
                    ON CONFLICT (memory_id)
                    DO UPDATE SET
                        embedding = EXCLUDED.embedding,
                        model = EXCLUDED.model,
                        created_at = NOW()
                    """,
                    (
                        int(memory_id),
                        vector,
                        model,
                    ),
                )

    def save(
        self,
        memory_id: int,
        embedding,
        model: Optional[str] = None,
    ) -> None:
        """
        Direct save interface.
        """

        self.add(
            memory_id=memory_id,
            embedding=embedding,
            model=model,
        )

    # =========================================================
    # GET
    # =========================================================

    def get(
        self,
        memory_id: int,
    ) -> Optional[list[float]]:
        """
        Retrieve an embedding by memory ID.
        """

        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    SELECT embedding::text
                    FROM memory_embeddings
                    WHERE memory_id = %s
                    """,
                    (int(memory_id),),
                )

                row = cur.fetchone()

                if row is None:
                    return None

                vector_text = row[0].strip("[]")

                if not vector_text:
                    return []

                return [
                    float(value)
                    for value in vector_text.split(",")
                ]

    # =========================================================
    # SEARCH
    # =========================================================

    def search(
        self,
        query_embedding,
        limit: int = 5,
    ) -> list[dict]:
        """
        Search embeddings using cosine distance.

        Returns the same structure expected by the existing
        MemoryManager:

            [
                {
                    "memory_id": 123,
                    "score": 0.91
                }
            ]
        """

        if limit < 1:
            return []

        vector = self._vector_literal(query_embedding)

        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    SELECT
                        memory_id,
                        1 - (embedding <=> %s::vector) AS similarity
                    FROM memory_embeddings
                    ORDER BY embedding <=> %s::vector
                    LIMIT %s
                    """,
                    (
                        vector,
                        vector,
                        int(limit),
                    ),
                )

                return [
                    {
                        "memory_id": int(memory_id),
                        "score": float(similarity),
                    }
                    for memory_id, similarity in cur.fetchall()
                ]

    # =========================================================
    # REMOVE
    # =========================================================

    def remove(
        self,
        memory_id: int,
    ) -> bool:
        """
        Remove an embedding.

        Compatible with the existing MemoryManager interface.
        """

        return self.delete(memory_id)

    # =========================================================
    # DELETE
    # =========================================================

    def delete(
        self,
        memory_id: int,
    ) -> bool:
        """
        Delete an embedding by memory ID.
        """

        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    DELETE FROM memory_embeddings
                    WHERE memory_id = %s
                    """,
                    (int(memory_id),),
                )

                return cur.rowcount > 0

    # =========================================================
    # COUNT
    # =========================================================

    def count(self) -> int:
        """
        Return the number of stored embeddings.
        """

        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    SELECT COUNT(*)
                    FROM memory_embeddings
                    """
                )

                return int(cur.fetchone()[0])

