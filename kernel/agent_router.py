import math


class AgentRouter:
    """Hybrid router: combines unambiguous keyword scoring with semantic similarity."""

    CREATIVE_KEYWORDS = {
        "story", "plot", "character", "scene", "novel", "chapter",
        "dialogue", "worldbuilding", "lore", "poem", "creative",
        "narrative", "essay", "blog", "outline", "backstory",
        "fiction", "fantasy", "sci-fi", "screenplay",
    }

    TECHNICAL_KEYWORDS = {
        "python", "program", "code", "function", "bug", "error", "debug",
        "sql", "database", "postgres", "api", "algorithm", "prime", "sum",
        "class", "docker", "git", "install", "server", "backend", "script",
        "frontend", "html", "css", "javascript", "react", "query", "loop",
        "array", "sort", "calculate", "java", "c++", "linux",
    }

    AGENT_DESCRIPTIONS = {
        "technical_engineer": (
            "Software engineering, writing programs, algorithms, math calculations, "
            "debugging code, Python, SQL, databases, PostgreSQL, Docker, APIs, "
            "and system architecture."
        ),
        "creative_director": (
            "Creative writing, fiction, storytelling, novel chapters, moody scenes, "
            "character backstories, dialogue, plot outlines, worldbuilding, and poetry."
        ),
    }

    def __init__(self, agent_manager, default_agent: str = "technical_engineer", embedder=None):
        self.agent_manager = agent_manager
        self.default_agent = default_agent
        self.embedder = embedder
        self._agent_vectors = None

    def _cosine_similarity(self, a, b) -> float:
        dot = sum(x * y for x, y in zip(a, b))
        norm_a = math.sqrt(sum(x * x for x in a))
        norm_b = math.sqrt(sum(y * y for y in b))
        return dot / (norm_a * norm_b) if norm_a and norm_b else 0.0

    def _semantic_score(self, query: str) -> str | None:
        if self.embedder is None:
            return None

        if self._agent_vectors is None:
            self._agent_vectors = {
                name: self.embedder.encode(desc)
                for name, desc in self.AGENT_DESCRIPTIONS.items()
            }

        query_vec = self.embedder.encode(query)
        scores = {
            name: self._cosine_similarity(query_vec, vec)
            for name, vec in self._agent_vectors.items()
        }
        return max(scores, key=scores.get)

    def select_agent_name(self, query: str) -> str:
        text = query.lower()

        creative_score = sum(1 for kw in self.CREATIVE_KEYWORDS if kw in text)
        technical_score = sum(1 for kw in self.TECHNICAL_KEYWORDS if kw in text)

        if creative_score > technical_score:
            return "creative_director"
        if technical_score > creative_score:
            return "technical_engineer"

        # Ambiguous / tied query -> fall back to semantic similarity
        semantic_choice = self._semantic_score(query)
        if semantic_choice:
            return semantic_choice

        return self.default_agent

    def route(self, query: str):
        agent_name = self.select_agent_name(query)
        return agent_name, self.agent_manager.get(agent_name)
