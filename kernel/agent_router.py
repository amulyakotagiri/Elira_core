import math


class AgentRouter:
    """Hybrid router: combines keyword matching and semantic similarity via weighted RRF + MRF tie-breaking."""

    AGENT_KEYWORDS = {
        "personal_finance_agent": {
            "save", "saving", "savings", "budget", "emergency fund", "sip",
            "mutual fund", "personal finance", "salary", "debt", "credit card",
            "loan", "emi", "insurance", "compound", "investing", "investment",
            "rupees", "inr", "expense tracker", "retirement", "ppf", "elss",
            "income tax", "freelancer finance",
            "groceries", "grocery", "rent", "spend", "spent", "personal",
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
            "focus", "features", "build", "building", "trade-off", "tradeoff",
        },
        "marketing_agent": {
            "marketing", "brand", "positioning", "messaging", "copywriting",
            "content creation", "seo", "social media", "campaign", "campaigns",
            "paid ads", "lead generation", "landing page", "landing pages",
            "customer acquisition", "linkedin", "launch", "zero-budget",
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
    "planning_agent": {
        "plan", "planning", "roadmap", "milestone", "milestones", "sprint",
        "timeline", "schedule", "breakdown", "step by step", "task list",
        "tasks", "dependency", "dependencies", "critical path", "deliverable",
        "execution plan", "rollout", "checklist", "deadline",
    },
    "research_agent": {
        "research", "analyze", "analysis", "competitor analysis", "market research",
        "benchmark", "compare", "comparison", "survey", "findings", "trends",
        "industry", "sources", "deep dive", "investigate", "validate",
        "landscape", "study", "report",
    },
    }
    



    AGENT_DESCRIPTIONS = {
        "personal_finance_agent": (
            "Personal finance coaching, saving money, monthly budgets, emergency funds, "
            "SIP, mutual funds, debt management, loans, EMIs, personal investing, "
            "groceries, rent, compounding, and individual taxes in India."
        ),
        "corporate_finance_agent": (
            "Corporate finance, company accounting, income statement, P&L, revenue, "
            "expenses, net profit margin, cash flow, burn rate, runway, "
            "how fast a company runs out of money or goes broke, spending vs earning, "
            "unit economics, invoices, GST, and business financial analysis."
        ),
        "strategy_agent": (
            "Business strategy, deciding what to do next, trade-offs, "
            "deciding whether to build more product features first or focus on getting customers, "
            "competitive positioning, business models, prioritization, go-to-market planning, "
            "pricing strategy, scaling, SWOT analysis, OKRs, and high-level entrepreneurial decisions."
        ),
        "marketing_agent": (
            "Marketing strategy, brand positioning, messaging, copywriting, "
            "getting people to notice a new app or product without paying for ads, "
            "organic growth, content creation, SEO, social media, campaigns, paid ads, "
            "lead generation, landing pages, and customer acquisition."
        ),
        "sales_agent": (
            "Sales coaching, outbound outreach, cold emails and DMs, discovery calls, "
            "convincing a prospect who says the price is too expensive, pitch scripts, "
            "objection handling, deal negotiation, pipeline management, and closing paying clients."
        ),
        # In AGENT_DESCRIPTIONS:
        "planning_agent": (
            "Execution planning, breaking a big goal into phased roadmaps, sprints, "
            "milestones, task lists, dependencies, deadlines, schedules, rollout plans, "
            "and step-by-step checklists."
        ),
        "research_agent": (
            "Market research, competitor analysis, benchmarking, comparing tools or markets, "
            "industry trends, fact-finding briefs, deep-dive investigations, and validating assumptions."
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

    def _semantic_scores(self, query: str) -> dict[str, float]:
        if self.embedder is None:
            return {}

        if self._agent_vectors is None:
            self._agent_vectors = {
                name: self.embedder.encode(desc)
                for name, desc in self.AGENT_DESCRIPTIONS.items()
            }

        query_vec = self.embedder.encode(query)
        return {
            name: self._cosine_similarity(query_vec, vec)
            for name, vec in self._agent_vectors.items()
        }

    def score_agents(self, query: str, rrf_k: int = 60, kw_weight: float = 1.0, sem_weight: float = 1.2) -> dict[str, float]:
        text = query.lower()

        kw_scores = {
            agent_name: sum(1 for kw in keywords if kw in text)
            for agent_name, keywords in self.AGENT_KEYWORDS.items()
        }

        sem_scores = self._semantic_scores(query)
        if not sem_scores:
            return kw_scores

        kw_ranked = sorted(
            [name for name, s in kw_scores.items() if s > 0],
            key=lambda n: kw_scores[n],
            reverse=True,
        )
        kw_ranks = {name: rank for rank, name in enumerate(kw_ranked, start=1)}

        sem_ranked = sorted(sem_scores, key=lambda n: sem_scores[n], reverse=True)
        sem_ranks = {name: rank for rank, name in enumerate(sem_ranked, start=1)}

        fused = {}
        for name in self.AGENT_KEYWORDS:
            rrf_kw = (kw_weight / (rrf_k + kw_ranks[name])) if name in kw_ranks else 0.0
            rrf_sem = (sem_weight / (rrf_k + sem_ranks[name])) if name in sem_ranks else 0.0
            raw_sem = sem_scores.get(name, 0.0) * 0.001
            fused[name] = rrf_kw + rrf_sem + raw_sem

        return fused

    def select_agent_name(self, query: str) -> str:
        fused_scores = self.score_agents(query)
        best_agent = max(fused_scores, key=fused_scores.get)
        if fused_scores[best_agent] == 0:
            return self.default_agent
        return best_agent

    def route(self, query: str):
        agent_name = self.select_agent_name(query)
        return agent_name, self.agent_manager.get(agent_name)
