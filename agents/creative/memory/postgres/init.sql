-- ============================================================
-- ELIRA MEMORY DATABASE INITIALIZATION
-- PostgreSQL 18
-- pgvector
-- Apache AGE
-- ============================================================


-- ------------------------------------------------------------
-- Extensions
-- ------------------------------------------------------------

CREATE EXTENSION IF NOT EXISTS vector;
CREATE EXTENSION IF NOT EXISTS age;

LOAD 'age';


-- ------------------------------------------------------------
-- IMPORTANT:
-- Keep normal application tables in public schema.
-- AGE graph creation requires ag_catalog in search_path.
-- ------------------------------------------------------------

SET search_path = public;


-- ------------------------------------------------------------
-- Create AGE graph
-- ------------------------------------------------------------

SET search_path = ag_catalog, public;

SELECT ag_catalog.create_graph('elira_memory_graph');

SET search_path = public;

-- ------------------------------------------------------------
-- Memories
-- ------------------------------------------------------------

CREATE TABLE IF NOT EXISTS public.memories (
    id BIGSERIAL PRIMARY KEY,

    category TEXT NOT NULL,
    title TEXT NOT NULL,
    content TEXT NOT NULL,

    source TEXT DEFAULT '',

    importance INTEGER NOT NULL DEFAULT 5
        CHECK (importance >= 1 AND importance <= 10),

    tags JSONB NOT NULL DEFAULT '[]'::jsonb,
    metadata JSONB NOT NULL DEFAULT '{}'::jsonb,

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    accessed_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    access_count INTEGER NOT NULL DEFAULT 0,

    scope TEXT NOT NULL DEFAULT 'global',

    agent_id TEXT,
    owner_id TEXT,
    project_id TEXT,

    confidence DOUBLE PRECISION NOT NULL DEFAULT 1.0
        CHECK (confidence >= 0.0 AND confidence <= 1.0),

    provenance JSONB NOT NULL DEFAULT '{}'::jsonb,

    expires_at TIMESTAMPTZ,

    decay_rate DOUBLE PRECISION NOT NULL DEFAULT 0.0,

    status TEXT NOT NULL DEFAULT 'active',

    version INTEGER NOT NULL DEFAULT 1
);


-- ------------------------------------------------------------
-- Memory embeddings
-- ------------------------------------------------------------

CREATE TABLE IF NOT EXISTS public.memory_embeddings (
    memory_id BIGINT PRIMARY KEY
        REFERENCES public.memories(id)
        ON DELETE CASCADE,

    embedding vector(1536),

    model TEXT,

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);


-- ------------------------------------------------------------
-- Memory indexes
-- ------------------------------------------------------------

CREATE INDEX IF NOT EXISTS idx_memories_category
    ON public.memories(category);

CREATE INDEX IF NOT EXISTS idx_memories_scope
    ON public.memories(scope);

CREATE INDEX IF NOT EXISTS idx_memories_agent_id
    ON public.memories(agent_id);

CREATE INDEX IF NOT EXISTS idx_memories_owner_id
    ON public.memories(owner_id);

CREATE INDEX IF NOT EXISTS idx_memories_project_id
    ON public.memories(project_id);

CREATE INDEX IF NOT EXISTS idx_memories_status
    ON public.memories(status);

CREATE INDEX IF NOT EXISTS idx_memories_created_at
    ON public.memories(created_at);

CREATE INDEX IF NOT EXISTS idx_memories_tags
    ON public.memories USING GIN(tags);

CREATE INDEX IF NOT EXISTS idx_memories_metadata
    ON public.memories USING GIN(metadata);

CREATE INDEX IF NOT EXISTS idx_memories_provenance
    ON public.memories USING GIN(provenance);


-- ------------------------------------------------------------
-- Apache AGE graph
-- ------------------------------------------------------------

SET search_path = ag_catalog, public;

SELECT ag_catalog.create_graph('elira_memory_graph');

SET search_path = public;


-- ------------------------------------------------------------
-- Initialization complete
-- ------------------------------------------------------------

SELECT
    'ELIRA MEMORY DATABASE INITIALIZED' AS status;