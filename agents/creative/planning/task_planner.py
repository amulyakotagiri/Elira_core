import re

from ai.capabilities.capability import Capability

from planning.plan import Plan
from planning.task import Task


class TaskPlanner:
    """
    Converts a user request into executable tasks.
    """

    def create_plan(
        self,
        user_request: str
    ) -> Plan:

        request = user_request.lower()

        plan = Plan()

        capability = Capability.CREATIVE_WRITING

        if "brainstorm" in request:

            capability = Capability.BRAINSTORMING

        elif "continue" in request:

            capability = Capability.CREATIVE_WRITING

        elif "edit" in request:

            capability = Capability.STRUCTURAL_EDITING

        elif "proofread" in request:

            capability = Capability.PROOFREADING

        elif "research" in request:

            capability = Capability.RESEARCH

        chapter = None

        match = re.search(
            r"chapter\s+(\d+)",
            request
        )

        if match:

            chapter = int(match.group(1))

        task = Task(

            name="Primary Task",

            capability=capability,

            user_request=user_request,

            target_chapter=chapter

        )

        plan.add_task(task)

        return plan