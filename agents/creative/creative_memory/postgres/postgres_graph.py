from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Optional
import json

import psycopg


@dataclass
class GraphRelationship:
    """
    Compatibility relationship object used by MemoryManager.

    Apache AGE is the persistent backend.
    """

    source_id: int
    target_id: int
    relationship_type: str
    strength: float = 1.0
    metadata: dict[str, Any] = field(default_factory=dict)


class PostgresGraphStore:
    """
    PostgreSQL + Apache AGE graph storage for ELIRA memory relationships.

    PostgreSQL remains the canonical database.
    Apache AGE stores memory nodes and their relationships.

    This class intentionally preserves the relationship interface
    expected by MemoryManager.
    """

    def __init__(
        self,
        host: str = "localhost",
        port: int = 5432,
        database: str = "elira_memory",
        user: str = "elira",
        password: str = "elira_dev_password",
        graph_name: str = "elira_memory_graph",
    ):
        self.connection_string = (
            f"host={host} "
            f"port={port} "
            f"dbname={database} "
            f"user={user} "
            f"password={password}"
        )

        self.graph_name = graph_name

    # ========================================================
    # CONNECTION
    # ========================================================

    def _connect(self):
        conn = psycopg.connect(self.connection_string)

        with conn.cursor() as cur:
            try:
                cur.execute("LOAD 'age'")
            except Exception:
                conn.rollback()
                return conn
            cur.execute("SET search_path = ag_catalog, public")

        return conn

    # ========================================================
    # SAFETY HELPERS
    # ========================================================

    @staticmethod
    def _escape_cypher_string(value: str) -> str:
        return (
            str(value)
            .replace("\\", "\\\\")
            .replace("'", "\\'")
        )

    @staticmethod
    def _validate_relationship_type(relationship_type: str) -> str:
        if not relationship_type:
            raise ValueError("relationship_type cannot be empty.")

        if not relationship_type.replace("_", "").isalnum():
            raise ValueError(
                "relationship_type must contain only "
                "letters, numbers, and underscores."
            )

        return relationship_type

    # ========================================================
    # GRAPH STATUS
    # ========================================================

    def graph_exists(self) -> bool:
        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    SELECT EXISTS (
                        SELECT 1
                        FROM ag_catalog.ag_graph
                        WHERE name = %s
                    )
                    """,
                    (self.graph_name,),
                )

                return bool(cur.fetchone()[0])

    # ========================================================
    # MEMORY NODES
    # ========================================================

    def add_memory_node(
        self,
        memory_id,
        title: str = "",
        category: str = "",
    ):
        safe_title = self._escape_cypher_string(title)
        safe_category = self._escape_cypher_string(category)

        query = f"""
            SELECT *
            FROM cypher('{self.graph_name}', $$
                MERGE (m:Memory {{memory_id: {int(memory_id)}}})
                SET
                    m.title = '{safe_title}',
                    m.category = '{safe_category}'
                RETURN m
            $$) AS (m agtype);
        """

        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(query)
                cur.fetchall()

    # ========================================================
    # RELATIONSHIP API
    # ========================================================

    def add(
        self,
        source_id: int,
        target_id: int,
        relationship_type: str,
        strength: float = 1.0,
        metadata: Optional[dict[str, Any]] = None,
    ) -> GraphRelationship:

        relationship_type = self._validate_relationship_type(
            relationship_type
        )

        source_id = int(source_id)
        target_id = int(target_id)
        strength = float(strength)

        metadata = dict(metadata or {})

        # Ensure both nodes exist.
        self.add_memory_node(source_id)
        self.add_memory_node(target_id)

        safe_metadata = self._escape_cypher_string(
            json.dumps(metadata)
        )

        query = f"""
            SELECT *
            FROM cypher('{self.graph_name}', $$
                MATCH
                    (source:Memory {{memory_id: {source_id}}}),
                    (target:Memory {{memory_id: {target_id}}})
                MERGE (source)-[r:{relationship_type}]->(target)
                SET
                    r.strength = {strength},
                    r.metadata = '{safe_metadata}'
                RETURN r
            $$) AS (r agtype);
        """

        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(query)
                cur.fetchall()

        return GraphRelationship(
            source_id=source_id,
            target_id=target_id,
            relationship_type=relationship_type,
            strength=strength,
            metadata=metadata,
        )

    # ========================================================
    # EXPLICIT RELATIONSHIP METHOD
    # ========================================================

    def add_relationship(
        self,
        source_memory_id,
        target_memory_id,
        relationship_type,
        strength=1.0,
        metadata=None,
    ):
        return self.add(
            source_id=source_memory_id,
            target_id=target_memory_id,
            relationship_type=relationship_type,
            strength=strength,
            metadata=metadata,
        )

    # ========================================================
    # READ RELATIONSHIPS
    # ========================================================
    def related_to(
        self,
        memory_id: int,
        relationship_type: Optional[str] = None,
        direction: str = "both",
    ) -> list[GraphRelationship]:

        memory_id = int(memory_id)

        if direction not in ("both", "out", "in"):
            raise ValueError(
                "direction must be 'both', 'out', or 'in'"
            )

        type_filter = ""

        if relationship_type is not None:
            relationship_type = self._validate_relationship_type(
                relationship_type
            )

            type_filter = f":{relationship_type}"

        # ---------------------------------------------------------
        # Direction-aware graph pattern
        # ---------------------------------------------------------

        if direction == "out":

            relationship_pattern = (
                f"(source:Memory {{memory_id: {memory_id}}})"
                f"-[r{type_filter}]->"
                "(target:Memory)"
            )

        elif direction == "in":

            relationship_pattern = (
                "(source:Memory)"
                f"-[r{type_filter}]->"
                f"(target:Memory {{memory_id: {memory_id}}})"
            )

        else:

            relationship_pattern = (
                f"(source:Memory)-[r{type_filter}]-(target:Memory)"
            )

        query = f"""
            SELECT source_id,
                target_id,
                relationship_type,
                strength,
                metadata
            FROM cypher('{self.graph_name}', $$
                MATCH
                    {relationship_pattern}
                RETURN
                    source.memory_id,
                    target.memory_id,
                    label(r),
                    r.strength,
                    r.metadata
            $$) AS (
                source_id agtype,
                target_id agtype,
                relationship_type agtype,
                strength agtype,
                metadata agtype
            );
        """

        results: list[GraphRelationship] = []

        with self._connect() as conn:
            with conn.cursor() as cur:

                cur.execute(query)

                for row in cur.fetchall():

                    source_id = int(
                        str(row[0])
                    )

                    target_id = int(
                        str(row[1])
                    )

                    relationship_type_value = str(
                        row[2]
                    )

                    if relationship_type_value.startswith('"'):

                        try:
                            relationship_type_value = json.loads(
                                relationship_type_value
                            )

                        except Exception:

                            relationship_type_value = (
                                relationship_type_value.strip('"')
                            )

                    strength_value = row[3]

                    try:

                        strength_value = float(
                            strength_value
                        )

                    except Exception:

                        strength_value = 1.0

                    metadata_value = {}

                    if row[4] is not None:

                        raw_metadata = str(
                            row[4]
                        )

                        try:

                            metadata_value = json.loads(
                                raw_metadata
                            )

                        except Exception:

                            metadata_value = {}

                    results.append(
                        GraphRelationship(
                            source_id=source_id,
                            target_id=target_id,
                            relationship_type=str(
                                relationship_type_value
                            ),
                            strength=strength_value,
                            metadata=metadata_value,
                        )
                    )

        return results
    # ========================================================
    # RELATED MEMORY IDS
    # ========================================================

    def related_memory_ids(
        self,
        memory_id,
        relationship_type=None,
        direction="both",
    ) -> list[int]:
        """
        Return IDs of related memories.

        direction:
            "both" -> incoming + outgoing
            "out"  -> outgoing only
            "in"   -> incoming only
        """

        relationships = self.related_to(
            memory_id,
            relationship_type,
            direction=direction,
        )

        results = []

        memory_id = int(
            memory_id
        )

        for relationship in relationships:

            if direction == "out":

                if relationship.source_id != memory_id:
                    continue

                other_id = relationship.target_id

            elif direction == "in":

                if relationship.target_id != memory_id:
                    continue

                other_id = relationship.source_id

            else:

                if relationship.source_id == memory_id:

                    other_id = relationship.target_id

                elif relationship.target_id == memory_id:

                    other_id = relationship.source_id

                else:

                    continue

            if other_id not in results:

                results.append(
                    other_id
                )

        return results

    # ========================================================
    # REMOVE RELATIONSHIP
    # ========================================================

    def remove(
        self,
        source_id: int,
        target_id: int,
        relationship_type: Optional[str] = None,
    ) -> bool:

        source_id = int(source_id)
        target_id = int(target_id)

        type_filter = ""

        if relationship_type is not None:
            relationship_type = self._validate_relationship_type(
                relationship_type
            )

            type_filter = f":{relationship_type}"

        query = f"""
            SELECT *
            FROM cypher('{self.graph_name}', $$
                MATCH
                    (source:Memory {{memory_id: {source_id}}})
                    -[r{type_filter}]->
                    (target:Memory {{memory_id: {target_id}}})
                DELETE r
                RETURN 1
            $$) AS (result agtype);
        """

        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(query)
                rows = cur.fetchall()

        return len(rows) > 0

    # ========================================================
    # DELETE MEMORY NODE
    # ========================================================

    def delete_memory_node(self, memory_id):
        memory_id = int(memory_id)

        query = f"""
            SELECT *
            FROM cypher('{self.graph_name}', $$
                MATCH (m:Memory {{memory_id: {memory_id}}})
                DETACH DELETE m
                RETURN 1
            $$) AS (result agtype);
        """

        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(query)
                rows = cur.fetchall()

        return len(rows) > 0

    # ========================================================
    # RELATIONSHIP COUNT
    # ========================================================

    def count(self) -> int:
        query = f"""
            SELECT COUNT(*)
            FROM cypher('{self.graph_name}', $$
                MATCH ()-[r]->()
                RETURN r
            $$) AS (r agtype);
        """

        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(query)
                return int(cur.fetchone()[0])
