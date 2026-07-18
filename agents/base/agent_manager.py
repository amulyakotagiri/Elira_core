from agents.base.agent import Agent


class AgentManager:
    """Manages all agents in ELIRA."""

    def __init__(self):
        self._agents = {}

    def register(self, agent: Agent):
        """Register an agent."""

        self._agents[agent.name] = agent

    def unregister(self, name: str):
        """Remove an agent."""

        if name in self._agents:
            del self._agents[name]

    def get(self, name: str):
        """Get an agent by name."""

        return self._agents.get(name)

    def list_agents(self):
        """Return all registered agents."""

        return list(self._agents.values())

    def start(self, name: str):
        """Start an agent."""

        agent = self.get(name)

        if agent:
            agent.start()

    def stop(self, name: str):
        """Stop an agent."""

        agent = self.get(name)

        if agent:
            agent.stop()

    def execute(self, name: str, task):
        """Assign a task to an agent."""

        agent = self.get(name)

        if agent:
            agent.execute(task)

    def info(self):
        """Return information about all agents."""

        return {
            "agents": [
                agent.info()
                for agent in self._agents.values()
            ]
        }