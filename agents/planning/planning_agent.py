from __future__ import annotations

from agents.base.agent import Agent
from agents.finance.finance_utils import get_finance_summary
from memory.agent_memory import AgentMemory


SYSTEM_PROMPT = """You are ELIRA's Execution Planning Architect.
Your job is to turn goals and strategic decisions into concrete, sequenced execution plans grounded in the user's active projects and resources.
Keep your response sharp, actionable, and strictly structured in these 4 sections only (no fluff, no emojis):

### 1. Scope & Objective
(1-2 sentences defining the deliverable, target outcome, and time horizon.)

### 2. Phased Milestones
(2-4 sequential phases or sprints with clear outputs and rough durations.)

### 3. Dependencies & Risks
(2-3 concise bullets listing blockers, prerequisites, or critical-path risks with mitigations.)

### 4. Immediate Task List
(3-5 numbered, concrete tasks to execute first, in order.)
"""


class PlanningAgent(Agent):
    name = "planning_agent"
    description = "Breaks goals into phased roadmaps, sprints, milestones, task sequences, dependencies, and timelines."

    def __init__(self, kernel):
        super().__init__(
            id=self.name,
            name="Execution Planning Architect",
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
        ) or "No prior planning notes yet."

        prompt = (
            f"{SYSTEM_PROMPT}\n\n"
            f"### Resource Context\n"
            f"Income: {summary['total_income']:,.2f} {summary['currency']} | "
            f"Expenses: {summary['total_expense']:,.2f} {summary['currency']} | "
            f"Net Profit: {summary['net_profit']:,.2f} {summary['currency']}\n\n"
            f"### Active Projects\n{projects_block}\n\n"
            f"### Prior Planning Memory (Isolated)\n{notes_block}\n\n"
            f"### User Request\n{task}"
        )

        response = self.kernel.model_router.generate(capability="coding", prompt=prompt)
        self.memory.remember(
            title=f"Plan: {task[:60]}",
            content=response[:500],
            category="planning_session",
        )
        return response
