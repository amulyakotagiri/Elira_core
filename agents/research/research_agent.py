from __future__ import annotations

from agents.base.agent import Agent
from memory.agent_memory import AgentMemory


SYSTEM_PROMPT = """You are ELIRA's Market & Technical Research Analyst.
Synthesize findings clearly, separate verified facts from assumptions, and focus on decision-ready insights.
Keep your response sharp, objective, and strictly structured in these 4 sections only (no fluff, no emojis):

### 1. Research Question
(1-2 sentences restating what is being investigated and why it matters.)

### 2. Key Findings
(3-4 concise bullets covering core facts, patterns, market signals, or benchmarks.)

### 3. Gaps & Assumptions
(2-3 bullets flagging what still needs verification or primary data collection.)

### 4. Recommended Next Queries
(3 numbered, specific follow-up questions or validation experiments to run next.)
"""


class ResearchAgent(Agent):
    name = "research_agent"
    description = "Handles market research, competitor analysis, trend synthesis, benchmarking, and fact-finding briefs."

    def __init__(self, kernel):
        super().__init__(
            id=self.name,
            name="Research Analyst",
            description=self.description,
            kernel=kernel,
        )
        self.memory = AgentMemory(self.name)

    def execute(self, task: str) -> str:
        projects = self.kernel.shared_memory.get_events("projects", limit=10)
        projects_block = "\n".join(
            f"- {p.get('name', 'Unnamed')} ({p.get('status', 'active')}): {p.get('notes', '')}"
            for p in projects
        ) or "No projects recorded yet."

        private_notes = self.memory.recall(limit=8)
        notes_block = "\n".join(
            f"- {n['title']}: {n['content']}" for n in private_notes
        ) or "No prior research notes yet."

        prompt = (
            f"{SYSTEM_PROMPT}\n\n"
            f"### Active Projects\n{projects_block}\n\n"
            f"### Prior Research Memory (Isolated)\n{notes_block}\n\n"
            f"### User Request\n{task}"
        )

        response = self.kernel.model_router.generate(capability="coding", prompt=prompt)
        self.memory.remember(
            title=f"Research: {task[:60]}",
            content=response[:500],
            category="research_session",
        )
        return response
