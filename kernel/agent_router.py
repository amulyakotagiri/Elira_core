import math


class AgentRouter:
    """Hybrid router: combines unambiguous keyword scoring with semantic similarity."""

    AGENT_KEYWORDS = {
        "personal_finance_agent": {
            "save", "saving", "savings", "budget", "emergency fund", "sip",
            "mutual fund", "personal finance", "salary", "debt", "credit card",
            "loan", "emi", "insurance", "compound", "investing", "investment",
            "rupees", "inr", "expense tracker", "retirement", "ppf", "elss",
            "income tax", "freelancer finance",
        },
        "corporate_finance_agent": {
            "profit", "margin", "net profit", "gross margin", "revenue", "p&l",
            "income statement", "balance sheet", "cash flow", "burn rate",
            "runway", "unit economics", "accounting", "ledger", "invoice",
            "gst", "company finance", "corporate finance", "operating expense",
            "opex", "capex", "cac", "ltv", "break even", "breakeven", "ebitda",
            "financial statement", "financial snapshot", "expenses",
        },
        "strategy_agent": {
            "strategy", "strategic", "roadmap", "pivot", "positioning",
            "competitive", "competitor", "moat", "prioritize", "priority",
            "business model", "decision", "scale", "scaling", "growth plan",
            "market entry", "go to market", "gtm", "vision", "okrs", "okr",
            "swot", "pricing strategy",
        },
        "marketing_agent": {
            "marketing", "brand", "positioning", "messaging", "copywriting",
            "content creation", "seo", "social media", "campaigns", "paid ads",
            "lead generation", "landing pages", "customer acquisition",
        },
        "sales_agent": {
            "sales", "sell", "selling", "outreach", "cold email", "cold dm",
            "pitch", "objection", "close", "closing", "deal", "pipeline",
            "prospect", "prospecting", "lead", "leads", "discovery call",
            "follow up", "negotiation", "pricing call", "crm", "b2b sales",
            "demo", "conversion", "pilot client",
        },
        "creative_director": {
            "story", "plot", "character", "scene", "novel", "chapter",
            "dialogue", "worldbuilding", "lore", "poem", "creative",
            "narrative", "essay", "blog", "outline", "backstory",
            "fiction", "fantasy", "sci-fi", "screenplay",
        },
        "technical_engineer": {
            "python", "program", "code", "function", "bug", "error", "debug",
            "sql", "database", "postgres", "api", "algorithm", "prime", "sum",
            "class", "docker", "git", "install", "server", "backend", "script",
            "frontend", "html", "css", "javascript", "react", "query", "loop",
            "array", "sort", "calculate", "java", "c++", "linux",
        },
    }

    AGENT_DESCRIPTIONS = {
        "personal_finance_agent": (
            "Personal finance coaching, saving money, monthly budgets, emergency funds, "
            "SIP, mutual funds, debt management, loans, EMIs, personal investing, "
            "compounding, and individual taxes in India."
        ),
        "corporate_finance_agent": (
            "Corporate finance, company accounting, income statement, P&L, revenue, "
            "expenses, net profit margin, cash flow, burn rate, runway, unit economics, "
            "invoices, GST, and business financial analysis."
        ),
        "strategy_agent": (
            "Business strategy, competitive positioning, business models, "
            "prioritization, go-to-market planning, pricing strategy, scaling, "
            "SWOT analysis, OKRs, and high-level entrepreneurial decisions."
        ),
        "marketing_agent": (
            "Marketing strategy, brand positioning, messaging, copywriting, "
            "content creation, SEO, social media, campaigns, paid ads, "
            "lead generation, landing pages, and customer acquisition."
        ),
        "sales_agent": (
            "Sales strategy, lead generation, customer relationship management, "
            "negotiation, closing deals, and revenue growth."
        ),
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

        scores = {
            agent_name: sum(1 for kw in keywords if kw in text)
            for agent_name, keywords in self.AGENT_KEYWORDS.items()
        }
        best_agent = max(scores, key=scores.get)
        best_score = scores[best_agent]

        # Clear winner with no tie -> return immediately
        if best_score > 0 and list(scores.values()).count(best_score) == 1:
            return best_agent

        # Ambiguous / tied query -> fall back to semantic similarity
        semantic_choice = self._semantic_score(query)
        if semantic_choice:
            return semantic_choice

        return self.default_agent

    def route(self, query: str):
        agent_name = self.select_agent_name(query)
        return agent_name, self.agent_manager.get(agent_name)
