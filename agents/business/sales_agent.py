from __future__ import annotations

from agents.base.agent import Agent
from agents.finance.finance_utils import get_finance_summary
from memory.agent_memory import AgentMemory


SYSTEM_PROMPT = """You are ELIRA's Sales Coach and Revenue Operator.
Ground every recommendation in the company's actual projects and verified financial numbers provided below.
Keep your response sharp, practical, and strictly structured in these 4 sections only (no fluff, no emojis):

### 1. Qualification & Target Profile
(1-2 sentences defining the ideal buyer persona and key buying trigger.)

### 2. Outreach / Pitch Angle
(1 short, ready-to-send cold message or discovery opener tailored to the target.)

### 3. Objection Handling
(2-3 concise bullets pairing a likely objection with a crisp response.)

### 4. Immediate Next Steps
(3 numbered, concrete sales actions to execute this week.)
"""


class SalesAgent(Agent):
    name = "sales_agent"
    description = "Handles outbound outreach, discovery calls, pitch scripts, objection handling, pipeline management, and closing deals."

    def __init__(self, kernel):
        super().__init__(
            id=self.name,
            name="Sales Coach",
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
        ) or "No prior sales notes yet."

        prompt = (
            f"{SYSTEM_PROMPT}\n\n"
            f"### Verified Financial Context\n"
            f"Income: {summary['total_income']:,.2f} {summary['currency']} | "
            f"Expenses: {summary['total_expense']:,.2f} {summary['currency']} | "
            f"Net Profit: {summary['net_profit']:,.2f} {summary['currency']}\n\n"
            f"### Active Projects\n{projects_block}\n\n"
            f"### Prior Sales Memory (Isolated)\n{notes_block}\n\n"
            f"### User Request\n{task}"
        )

        response = self.kernel.model_router.generate(capability="coding", prompt=prompt)
        self.memory.remember(
            title=f"Sales: {task[:60]}",
            content=response[:500],
            category="sales_session",
        )
        return response
