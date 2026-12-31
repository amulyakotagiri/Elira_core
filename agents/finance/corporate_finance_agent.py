from __future__ import annotations

from agents.base.agent import Agent
from agents.finance.finance_utils import get_finance_summary, render_income_statement
from memory.agent_memory import AgentMemory


SYSTEM_PROMPT = """You are ELIRA's Corporate Finance Accountant and Coach.
Do NOT repeat or recreate any financial statement or table—the verified statement is already displayed above your response.
Keep your answer strictly structured in these 3 short sections only:
### 1. Analysis
(2-3 concise bullets analyzing the verified numbers.)

### 2. Concept
(Briefly explain the corporate finance concept asked, with the formula in plain text.)

### 3. Next Action
(1-2 concrete steps for the user right now.)
"""


class CorporateFinanceAgent(Agent):
    name = "corporate_finance_agent"
    description = "Handles company accounting insights, cash flow, unit economics, and teaches corporate finance."

    def __init__(self, kernel):
        super().__init__(
            id=self.name,
            name="Corporate Finance Accountant",
            description=self.description,
            kernel=kernel,
        )
        self.memory = AgentMemory(self.name)

    def execute(self, task: str) -> str:
        summary = get_finance_summary(self.kernel.shared_memory, currency="INR")
        statement = render_income_statement(summary)

        projects = self.kernel.shared_memory.get_events("projects", limit=10)
        projects_block = "\n".join(
            f"- {p.get('name', 'Unnamed')} ({p.get('status', 'active')}): {p.get('notes', '')}"
            for p in projects
        ) or "No projects recorded yet."

        private_notes = self.memory.recall(limit=8)
        notes_block = "\n".join(
            f"- {n['title']}: {n['content']}" for n in private_notes
        ) or "No prior corporate finance notes yet."

        prompt = (
            f"{SYSTEM_PROMPT}\n\n"
            f"### Verified Numbers\n"
            f"Income: {summary['total_income']:,.2f} {summary['currency']} | "
            f"Expenses: {summary['total_expense']:,.2f} {summary['currency']} | "
            f"Net Profit: {summary['net_profit']:,.2f} {summary['currency']} | "
            f"Margin: {summary['net_profit_margin_pct']}\n\n"
            f"### Active Projects\n{projects_block}\n\n"
            f"### Prior Notes\n{notes_block}\n\n"
            f"### User Request\n{task}"
        )

        analysis = self.kernel.model_router.generate(capability="coding", prompt=prompt)
        full_response = f"{statement}\n\n---\n\n{analysis}"
        self.memory.remember(
            title=f"Analysis: {task[:60]}",
            content=analysis[:500],
            category="accounting_session",
        )
        return full_response
