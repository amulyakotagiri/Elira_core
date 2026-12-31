from __future__ import annotations

import os
import psycopg


def get_connection_string() -> str:
    host = os.getenv("PGHOST", "localhost")
    port = os.getenv("PGPORT", "5432")
    database = os.getenv("PGDATABASE", "elira_memory")
    user = os.getenv("PGUSER", "elira")
    password = os.getenv("PGPASSWORD", "elira_dev_password")
    return f"host={host} port={port} dbname={database} user={user} password={password}"


def get_connection() -> psycopg.Connection:
    return psycopg.connect(get_connection_string())