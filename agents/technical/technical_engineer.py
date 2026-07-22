from agents.base.agent import Agent
from agents.base.agent_state import AgentState


class TechnicalEngineer(Agent):
    """ELIRA's software engineering specialist."""

    def __init__(self, kernel, workspace=None):
        super().__init__(
            id="technical_engineer",
            name="Technical Engineer",
            description="Designs, builds, debugs, reviews and improves software.",
            kernel=kernel,
            workspace=workspace,
        )

    def plan(self, task):
        """Create a plan before executing."""

        self.kernel.logger.info(
            f"Technical Engineer is planning: {task}"
        )

    def execute(self, task):
        """Execute a software engineering task."""

        self.state = AgentState.BUSY

        self.plan(task)

        self.kernel.logger.info(
            f"Technical Engineer is executing: {task}"
        )

        response = self.kernel.model_router.generate(
            capability="coding",
            prompt=task,
        )

        self.state = AgentState.IDLE

        return response

    def explain(self):
        """Explain the completed work."""

        self.kernel.logger.info(
            "Technical Engineer is explaining the solution."
        )

    def review(self):
        """Review existing code."""

        self.kernel.logger.info(
            "Technical Engineer is reviewing the project."
        )