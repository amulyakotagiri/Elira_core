from __future__ import annotations

import json
from datetime import date
from typing import Any, Dict, List

from psycopg.types.json import Jsonb

from memory.db import get_connection


class SharedMemory:
    """Global cross-agent shared memory backed by PostgreSQL (scope='global')."""

    DOMAINS = ("projects", "business_events", "finance_events", "preferences")

    def __init__(self, json_path: str | None = None):
        # json_path kept optional for backwards compatibility with existing callers
        self.json_path = json_path

    def add_event(self, domain: str, data: Dict[str, Any], source: str = "personal_agent") -> None:
        if domain not in self.DOMAINS:
            raise ValueError(f"Unknown shared memory domain: {domain}")

        payload = dict(data)
        payload.setdefault("date", date.today().isoformat())
        title = (
            payload.get("name")
            or payload.get("summary")
            or payload.get("key")
            or domain
        )
        content = json.dumps(payload, ensure_ascii=False)

        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    INSERT INTO public.memories
                        (category, title, content, source, scope, agent_id, metadata, status)
                    VALUES
                        (%s, %s, %s, %s, 'global', NULL, %s, 'active')
                    """,
                    (domain, str(title), content, source, Jsonb(payload)),
                )
            conn.commit()

    def get_events(self, domain: str, limit: int = 50) -> List[Dict[str, Any]]:
        if domain not in self.DOMAINS:
            return []

        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    SELECT metadata
                    FROM public.memories
                    WHERE scope = 'global'
                      AND agent_id IS NULL
                      AND category = %s
                      AND status = 'active'
                    ORDER BY created_at ASC
                    LIMIT %s
                    """,
                    (domain, limit),
                )
                rows = cur.fetchall()
        return [row[0] for row in rows if row[0] is not None]

    def get_context_snapshot(self, limit_per_domain: int = 10, days=None, **kwargs) -> str:
        lines: List[str] = []
        for domain in self.DOMAINS:
            events = self.get_events(domain, limit=limit_per_domain)
            if not events:
                continue
            lines.append(f"[{domain}]")
            for ev in events:
                lines.append(f"- {json.dumps(ev, ensure_ascii=False)}")
        return "\n".join(lines) if lines else "No shared memory recorded yet."