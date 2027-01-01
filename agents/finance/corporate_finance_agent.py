from __future__ import annotations

from agents.base.agent import Agent
from agents.finance.finance_utils import get_finance_summary, render_income_statement
from memory.agent_memory import AgentMemory


INTERNAL_KEYWORDS = (
    "our ", "my ", "elira", "ledger", "snapshot",
    "revenue", "expense", "net profit", "p&l", "income statement",
    "cash flow", "runway", "burn rate",
)

INTERNAL_SYSTEM_PROMPT = """You are ELIRA's Corporate Finance Accountant and Coach.
Do NOT repeat or recreate any financial statement or table—the verified statement is already displayed above your response.
Keep your answer strictly structured in these 3 short sections only:
### 1. Analysis
(2-3 concise bullets analyzing the verified numbers.)

### 2. Concept
(Briefly explain the corporate finance concept asked, with the formula in plain text.)

### 3. Next Action
(1-2 concrete steps for the user right now.)
"""

EXTERNAL_SYSTEM_PROMPT = """You are ELIRA's Corporate Finance Accountant and Coach.
The user is asking about a general corporate finance topic or an external company's financial statement (NOT ELIRA's internal ledger).
Do NOT mention ELIRA's zero internal ledger unless asked.
Be genuinely helpful and clear:
1. If they ask about a specific company's 2025 balance sheet or report and no PDF/data is attached, clearly state that you don't have the live filing attached—do NOT invent exact rupee/dollar figures—AND immediately teach them the exact sections to read on that balance sheet (Assets: cash, receivables, PPE; Liabilities: debt, payables, deferred revenue; Equity: retained earnings, share capital) and the key ratios to check (Current Ratio, Debt-to-Equity, ROE).
2. Keep the explanation concise, structured, and easy for a founder to follow.
3. End with 1 line telling them they can paste the numbers or table here if they want an exact ratio-by-ratio breakdown.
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

    def _is_internal_ledger_query(self, task: str) -> bool:
        # Only inspect the user's actual request, not injected live research context
        user_part = task.split("### User Request")[-1] if "### User Request" in task else task
        t = user_part.lower()
        # Treat explicit "balance sheet" of another company as external unless user says "our/my/elira"
        if any(k in t for k in ("our ", "my ", "elira", "ledger", "snapshot")):
            return True
        if "balance sheet" in t or "annual report" in t:
            return False
        return any(k in t for k in INTERNAL_KEYWORDS)

    def execute(self, task: str) -> str:
        is_internal = self._is_internal_ledger_query(task)
        private_notes = self.memory.recall(limit=6)
        notes_block = "\n".join(
            f"- {n['title']}: {n['content']}" for n in private_notes
        ) or "No prior corporate finance notes yet."

        if is_internal:
            summary = get_finance_summary(self.kernel.shared_memory, currency="INR")
            statement = render_income_statement(summary)

            projects = self.kernel.shared_memory.get_events("projects", limit=10)
            projects_block = "\n".join(
                f"- {p.get('name', 'Unnamed')} ({p.get('status', 'active')}): {p.get('notes', '')}"
                for p in projects
            ) or "No projects recorded yet."

            prompt = (
                f"{INTERNAL_SYSTEM_PROMPT}\n\n"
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
        else:
            prompt = (
                f"{EXTERNAL_SYSTEM_PROMPT}\n\n"
                f"### Prior Notes\n{notes_block}\n\n"
                f"### User Request\n{task}"
            )
            full_response = self.kernel.model_router.generate(capability="coding", prompt=prompt)

        self.memory.remember(
            title=f"Analysis: {task[:60]}",
            content=full_response[:500],
            category="accounting_session",
        )
        return full_response
