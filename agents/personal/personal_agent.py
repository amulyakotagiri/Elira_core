import json
import re
from typing import Any, Dict, List

from agents.base.agent import Agent
from agents.base.agent_state import AgentState


EXTRACTION_PROMPT = """You are a structured memory extractor for ELIRA.
Read the user's message and extract ONLY explicit new facts worth remembering.
Return ONLY a valid JSON object with these keys (use empty lists if nothing applies):
{
  "projects": [{"name": "...", "status": "active", "notes": "..."}],
  "business_events": [{"summary": "...", "type": "sale|client|lead|milestone"}],
  "finance_events": [{"summary": "...", "type": "income|expense", "amount": 0, "currency": "INR"}],
  "preferences": [{"key": "...", "value": "..."}]
}

User message:
{message}
"""

REPLY_PROMPT = """You are ELIRA's Personal Assistant (the conversational front door).
Use the shared memory context below to stay aware of the user's ongoing projects, business, and finances.
Be concise, helpful, and natural. If the user just logged an update, briefly acknowledge it.

Shared Memory Context:
{context}

User message:
{message}
"""


class PersonalAgent(Agent):
    """Conversational front door that reads and updates SharedMemory."""

    def __init__(self, kernel, workspace=None):
        super().__init__(
            id="personal_agent",
            name="Personal Assistant",
            description=(
                "Handles everyday conversation, logs projects, business updates, "
                "finances, and preferences into shared memory, and provides context "
                "for other agents."
            ),
            kernel=kernel,
            workspace=workspace,
        )

    def _extract_and_store(self, message: str) -> List[str]:
        memory = getattr(self.kernel, "shared_memory", None)
        if memory is None:
            return []

        raw = self.kernel.model_router.generate(
            capability="coding",
            prompt=EXTRACTION_PROMPT.replace("{message}", message),
        )

        # Pull out the JSON object even if the model wraps it in markdown fences
        match = re.search(r"\{.*\}", raw, re.DOTALL)
        if not match:
            return []

        try:
            extracted: Dict[str, Any] = json.loads(match.group(0))
        except json.JSONDecodeError:
            return []

        logged: List[str] = []
        for domain in ("projects", "business_events", "finance_events", "preferences"):
            items = extracted.get(domain, [])
            if isinstance(items, list):
                for item in items:
                    if isinstance(item, dict) and item:
                        memory.add_event(domain, item)
                        logged.append(domain)
        return logged

    def execute(self, task: str) -> str:
        self.state = AgentState.BUSY
        self.kernel.logger.info(f"Personal Assistant handling: {task}")

        memory = getattr(self.kernel, "shared_memory", None)
        context = memory.get_context_snapshot(days=14) if memory else "No shared memory."

        # 1. Reply naturally with full context
        reply = self.kernel.model_router.generate(
            capability="coding",
            prompt=REPLY_PROMPT.format(context=context, message=task),
        )

        # 2. Extract and save any new structured updates to SharedMemory
        logged_domains = self._extract_and_store(task)
        if logged_domains:
            unique = ", ".join(sorted(set(logged_domains)))
            self.kernel.logger.info(f"Personal Assistant updated shared memory: {unique}")

        self.state = AgentState.IDLE
        return reply
