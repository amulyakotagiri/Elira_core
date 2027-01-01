from __future__ import annotations

import json
import os
import time
from typing import Any

import psycopg
from psycopg.rows import dict_row
from dotenv import load_dotenv

load_dotenv()


class StorageManager:
    """
    PostgreSQL persistence layer for ELIRA SaaS.
    Reuses the existing Postgres instance via DATABASE_URL.
    """

    def __init__(self, database_url: str | None = None):
        self.database_url = database_url or os.getenv("DATABASE_URL")
        if not self.database_url:
            raise ValueError("DATABASE_URL is not set in environment or .env")
        self._init_db()

    def _connect(self):
        return psycopg.connect(self.database_url, row_factory=dict_row)

    def _init_db(self) -> None:
        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    CREATE TABLE IF NOT EXISTS tenants (
                        user_id TEXT PRIMARY KEY,
                        plan TEXT NOT NULL DEFAULT 'free',
                        workspace TEXT NOT NULL,
                        daily_count INTEGER NOT NULL DEFAULT 0,
                        window_start DOUBLE PRECISION NOT NULL
                    )
                    """
                )
                cur.execute(
                    """
                    CREATE TABLE IF NOT EXISTS run_history (
                        id SERIAL PRIMARY KEY,
                        user_id TEXT NOT NULL REFERENCES tenants(user_id) ON DELETE CASCADE,
                        query TEXT NOT NULL,
                        steps_json JSONB NOT NULL,
                        final_output TEXT NOT NULL,
                        created_at DOUBLE PRECISION NOT NULL
                    )
                    """
                )
            conn.commit()

    def get_tenant(self, user_id: str) -> dict[str, Any] | None:
        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT * FROM tenants WHERE user_id = %s", (user_id,))
                row = cur.fetchone()
                return dict(row) if row else None

    def upsert_tenant(
        self,
        user_id: str,
        plan: str,
        workspace: str,
        daily_count: int,
        window_start: float,
    ) -> None:
        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    INSERT INTO tenants (user_id, plan, workspace, daily_count, window_start)
                    VALUES (%s, %s, %s, %s, %s)
                    ON CONFLICT (user_id) DO UPDATE SET
                        plan = EXCLUDED.plan,
                        workspace = EXCLUDED.workspace,
                        daily_count = EXCLUDED.daily_count,
                        window_start = EXCLUDED.window_start
                    """,
                    (user_id, plan, workspace, daily_count, window_start),
                )
            conn.commit()

    def log_run(
        self,
        user_id: str,
        query: str,
        steps: list[dict[str, str]],
        final_output: str,
    ) -> int:
        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    INSERT INTO run_history (user_id, query, steps_json, final_output, created_at)
                    VALUES (%s, %s, %s::jsonb, %s, %s)
                    RETURNING id
                    """,
                    (user_id, query, json.dumps(steps), final_output, time.time()),
                )
                run_id = cur.fetchone()["id"]
            conn.commit()
            return int(run_id)

    def get_history(self, user_id: str, limit: int = 20) -> list[dict[str, Any]]:
        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    SELECT id, user_id, query, steps_json, final_output, created_at
                    FROM run_history
                    WHERE user_id = %s
                    ORDER BY created_at DESC
                    LIMIT %s
                    """,
                    (user_id, limit),
                )
                rows = cur.fetchall()
                return [
                    {
                        "id": row["id"],
                        "user_id": row["user_id"],
                        "query": row["query"],
                        "steps": row["steps_json"],
                        "final_output": row["final_output"],
                        "created_at": row["created_at"],
                    }
                    for row in rows
                ]

    def _ensure_chat_table(self) -> None:
        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS public.chat_messages (
                        id BIGSERIAL PRIMARY KEY,
                        user_id TEXT NOT NULL,
                        agent_id TEXT NOT NULL,
                        session_id TEXT NOT NULL DEFAULT 'default',
                        role TEXT NOT NULL CHECK (role IN ('user', 'assistant')),
                        content TEXT NOT NULL,
                        created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
                    );
                    CREATE INDEX IF NOT EXISTS idx_chat_messages_lookup
                    ON public.chat_messages (user_id, agent_id, session_id, id DESC);
                """)
            conn.commit()

    def add_chat_message(
        self,
        user_id: str,
        agent_id: str,
        role: str,
        content: str,
        session_id: str = "default",
    ) -> dict:
        self._ensure_chat_table()
        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    INSERT INTO public.chat_messages (user_id, agent_id, session_id, role, content)
                    VALUES (%s, %s, %s, %s, %s)
                    RETURNING id, user_id, agent_id, session_id, role, content, created_at
                    """,
                    (user_id, agent_id, session_id, role, content),
                )
                row = cur.fetchone()
            conn.commit()
        return {
            "id": row["id"],
            "user_id": row["user_id"],
            "agent_id": row["agent_id"],
            "session_id": row["session_id"],
            "role": row["role"],
            "content": row["content"],
            "created_at": row["created_at"].isoformat(),
        }

    def get_chat_messages(
        self,
        user_id: str,
        agent_id: str,
        session_id: str = "default",
        limit: int = 30,
    ) -> list[dict]:
        self._ensure_chat_table()
        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    SELECT id, user_id, agent_id, session_id, role, content, created_at
                    FROM (
                        SELECT id, user_id, agent_id, session_id, role, content, created_at
                        FROM public.chat_messages
                        WHERE user_id = %s AND agent_id = %s AND session_id = %s
                        ORDER BY id DESC
                        LIMIT %s
                    ) sub
                    ORDER BY id ASC
                    """,
                    (user_id, agent_id, session_id, limit),
                )
                rows = cur.fetchall()
        return [
            {
                "id": r["id"],
                "user_id": r["user_id"],
                "agent_id": r["agent_id"],
                "session_id": r["session_id"],
                "role": r["role"],
                "content": r["content"],
                "created_at": r["created_at"].isoformat(),
            }
            for r in rows
        ]

    def clear_chat_messages(
        self,
        user_id: str,
        agent_id: str,
        session_id: str = "default",
    ) -> None:
        self._ensure_chat_table()
        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    DELETE FROM public.chat_messages
                    WHERE user_id = %s AND agent_id = %s AND session_id = %s
                    """,
                    (user_id, agent_id, session_id),
                )
            conn.commit()
