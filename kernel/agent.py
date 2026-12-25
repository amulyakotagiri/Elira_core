class AgentRouter:
    """Routes user queries to the best-matching agent by intent."""

    CREATIVE_KEYWORDS = {
        "story", "plot", "character", "scene", "write a", "draft",
        "novel", "chapter", "dialogue", "worldbuilding", "lore",
        "poem", "script", "creative", "narrative", "essay", "blog",
        "outline", "backstory", "fiction", "fantasy", "sci-fi",
    }

    TECHNICAL_KEYWORDS = {
        "python", "code", "function", "bug", "error", "debug", "sql",
        "database", "postgres", "api", "script", "algorithm", "prime",
        "class", "docker", "git", "install", "server", "backend",
        "frontend", "html", "css", "javascript", "react", "query",
    }

    def __init__(self, agent_manager, default_agent: str = "technical_engineer"):
        self.agent_manager = agent_manager
        self.default_agent = default_agent

    def select_agent_name(self, query: str) -> str:
        text = query.lower()

        creative_score = sum(1 for kw in self.CREATIVE_KEYWORDS if kw in text)
        technical_score = sum(1 for kw in self.TECHNICAL_KEYWORDS if kw in text)

        if creative_score > technical_score:
            return "creative_director"
        if technical_score > creative_score:
            return "technical_engineer"
        return self.default_agent

    def route(self, query: str):
        agent_name = self.select_agent_name(query)
        return agent_name, self.agent_manager.get(agent_name)