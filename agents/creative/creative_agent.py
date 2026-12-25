import os
import sys

from agents.base.agent import Agent
from agents.base.agent_state import AgentState

# Allow CreativeDirector's internal flat imports to resolve without rewriting every file
_CREATIVE_DIR = os.path.dirname(os.path.abspath(__file__))
if _CREATIVE_DIR not in sys.path:
    sys.path.insert(0, _CREATIVE_DIR)

from creative_director import CreativeDirector  # noqa: E402


class CreativeAgent(Agent):
    """ELIRA's creative writing and story orchestration specialist."""

    def __init__(self, kernel, workspace=None):
        super().__init__(
            id="creative_director",
            name="Creative Director",
            description="Manages creative writing projects, continuity, editing, and manuscripts.",
            kernel=kernel,
            workspace=workspace,
        )
        self.director = CreativeDirector()

    def create_project(self, title, genre):
        return self.director.create_project(title, genre)

    def open_project(self, title):
        return self.director.open_project(title)

    def execute(self, task):
        """Execute a creative task through the CreativeDirector pipeline."""
        self.state = AgentState.BUSY

        self.kernel.logger.info(
            f"Creative Director is executing: {task}"
        )

        try:
            response = self.director.handle(task)
        finally:
            self.state = AgentState.IDLE

        return response