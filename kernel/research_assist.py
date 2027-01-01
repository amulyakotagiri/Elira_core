from __future__ import annotations

import re

RESEARCH_KEYWORDS = (
    "latest", "current", "today", "recent", "news", "trend",
    "price", "pricing", "cost", "rate", "interest rate", "inflation",
    "stock", "share price", "market cap", "market size", "competitor",
    "benchmark", "annual report", "balance sheet", "earnings", "revenue",
    "regulation", "gst", "tax slab", "rule", "law", "stats", "statistics",
    "compare", "vs ", "search", "look up", "find out", "who is",
)

YEAR_PATTERN = re.compile(r"\b(202[4-9]|203\d)\b")


def needs_research(query: str, target_agent: str) -> bool:
    """Return True if the query likely needs fresh/external facts via research_agent."""
    if target_agent == "research_agent":
        return False
    # Skip coding/creative generation unless they explicitly ask to look something up
    q = query.lower()
    if target_agent in {"technical_engineer", "creative_director"}:
        return any(k in q for k in ("latest", "current", "search", "look up", "2026", "2027"))
    if YEAR_PATTERN.search(q):
        return True
    return any(k in q for k in RESEARCH_KEYWORDS)


def enrich_with_research(kernel, prompt: str, target_agent: str) -> str:
    """
    If target_agent needs external info, fetch it using research_agent first
    and attach it as grounded context. Falls back gracefully if search fails.
    """
    if not needs_research(prompt, target_agent):
        return prompt

    research_agent = kernel.agent_manager.get("research_agent")
    if research_agent is None:
        return prompt

    try:
        research_notes = research_agent.execute(prompt)
        if not research_notes or not research_notes.strip():
            return prompt
        return (
            f"### Live Research Context (fetched by Research Agent)\n"
            f"{research_notes.strip()}\n\n"
            f"Use the verified research above to answer the user accurately. "
            f"Do not invent numbers that aren't in the research.\n\n"
            f"### User Request\n{prompt}"
        )
    except Exception as exc:
        kernel.logger.info(f"Research assist skipped ({exc})")
        return prompt
