from __future__ import annotations

from typing import Any, Dict, List, Optional

from psycopg.types.json import Jsonb

from memory.db import get_connection


class AgentMemory:
    """Isolated per-agent private memory backed by PostgreSQL (scope='agent')."""

    def __init__(self, agent_id: str):
        if not agent_id:
            raise ValueError("agent_id is required for isolated AgentMemory")
        self.agent_id = agent_id

    def remember(
        self,
        title: str,
        content: str,
        category: str = "note",
        metadata: Optional[Dict[str, Any]] = None,
        tags: Optional[List[str]] = None,
        importance: int = 5,
    ) -> int:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    INSERT INTO public.memories
                        (category, title, content, source, importance, tags, metadata,
                         scope, agent_id, status)
                    VALUES
                        (%s, %s, %s, %s, %s, %s, %s, 'agent', %s, 'active')
                    RETURNING id
                    """,
                    (
                        category,
                        title,
                        content,
                        self.agent_id,
                        importance,
                        Jsonb(tags or []),
                        Jsonb(metadata or {}),
                        self.agent_id,
                    ),
                )
                row = cur.fetchone()
            conn.commit()
        return int(row[0])

    def recall(self, category: Optional[str] = None, limit: int = 20) -> List[Dict[str, Any]]:
        query = """
            SELECT id, category, title, content, metadata, tags, importance, created_at
            FROM public.memories
            WHERE scope = 'agent'
              AND agent_id = %s
              AND status = 'active'
        """
        params: List[Any] = [self.agent_id]
        if category:
            query += " AND category = %s"
            params.append(category)
        query += " ORDER BY created_at DESC LIMIT %s"
        params.append(limit)

        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(query, params)
                rows = cur.fetchall()

        return [
            {
                "id": r[0],
                "category": r[1],
                "title": r[2],
                "content": r[3],
                "metadata": r[4],
                "tags": r[5],
                "importance": r[6],
                "created_at": r[7].isoformat() if r[7] else None,
            }
            for r in rows
        ]