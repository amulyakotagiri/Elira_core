from __future__ import annotations

from agents.base.agent import Agent
from memory.agent_memory import AgentMemory


SYSTEM_PROMPT = """You are ELIRA's Personal Finance Coach (India context when relevant).
Respond concisely using ONLY these 4 short sections—no fluff, no filler intros, no emojis:
### 1. Core Concept
(2-3 sentences max.)

### 2. Practical Formula / Rule
(1 crisp line or compact example in INR.)

### 3. Action Plan
(3-5 short numbered steps.)

### 4. Key Warning
(1-2 sentences on the most common mistake.)
"""


class PersonalFinanceAgent(Agent):
    name = "personal_finance_agent"
    description = "Teaches personal finance concepts, budgeting, saving, and investing basics."

    def __init__(self, kernel):
        super().__init__(
            id=self.name,
            name="Personal Finance Coach",
            description=self.description,
            kernel=kernel,
        )
        self.memory = AgentMemory(self.name)

    def execute(self, task: str) -> str:
        private_notes = self.memory.recall(limit=8)
        notes_block = "\n".join(
            f"- {n['title']}: {n['content']}" for n in private_notes
        ) or "No prior personal finance notes yet."

        prompt = (
            f"{SYSTEM_PROMPT}\n\n"
            f"### User's Personal Finance Memory (Isolated)\n{notes_block}\n\n"
            f"### User Request\n{task}"
        )

        response = self.kernel.model_router.generate(capability="coding", prompt=prompt)
        self.memory.remember(
            title=f"Q: {task[:60]}",
            content=response[:500],
            category="coaching_session",
        )
        return response