from __future__ import annotations

from agents.base.agent import Agent
from agents.finance.finance_utils import get_finance_summary
from memory.agent_memory import AgentMemory


SYSTEM_PROMPT = """You are ELIRA's Business Strategy Coach and Chief Strategist.
Ground every recommendation in the company's actual projects and verified financial numbers provided below.
Keep your response sharp, actionable, and strictly structured in these 4 sections only (no fluff, no emojis):

### 1. Strategic Framing
(1-2 sentences defining the core decision, constraint, or opportunity.)

### 2. Options & Trade-offs
(2-3 concise bullets comparing the realistic strategic paths with clear pros/cons.)

### 3. Recommended Move
(1 clear choice with a 1-2 sentence rationale tied to current stage and resources.)

### 4. Immediate Next Steps
(3 numbered, concrete actions to execute this week.)
"""


class StrategyAgent(Agent):
    name = "strategy_agent"
    description = "Handles business strategy, positioning, prioritization, pricing strategy, and entrepreneurial decision-making."

    def __init__(self, kernel):
        super().__init__(
            id=self.name,
            name="Business Strategy Coach",
            description=self.description,
            kernel=kernel,
        )
        self.memory = AgentMemory(self.name)

    def execute(self, task: str) -> str:
        summary = get_finance_summary(self.kernel.shared_memory, currency="INR")
        projects = self.kernel.shared_memory.get_events("projects", limit=10)
        projects_block = "\n".join(
            f"- {p.get('name', 'Unnamed')} ({p.get('status', 'active')}): {p.get('notes', '')}"
            for p in projects
        ) or "No projects recorded yet."

        private_notes = self.memory.recall(limit=8)
        notes_block = "\n".join(
            f"- {n['title']}: {n['content']}" for n in private_notes
        ) or "No prior strategy notes yet."

        prompt = (
            f"{SYSTEM_PROMPT}\n\n"
            f"### Verified Financial Context\n"
            f"Income: {summary['total_income']:,.2f} {summary['currency']} | "
            f"Expenses: {summary['total_expense']:,.2f} {summary['currency']} | "
            f"Net Profit: {summary['net_profit']:,.2f} {summary['currency']}\n\n"
            f"### Active Projects\n{projects_block}\n\n"
            f"### Prior Strategy Memory (Isolated)\n{notes_block}\n\n"
            f"### User Request\n{task}"
        )

        response = self.kernel.model_router.generate(capability="coding", prompt=prompt)
        self.memory.remember(
            title=f"Strategy: {task[:60]}",
            content=response[:500],
            category="strategy_session",
        )
        return response
