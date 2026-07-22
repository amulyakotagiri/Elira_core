from agents.base.agent import Agent


class AgentManager:
    """Manages all AI agents in ELIRA."""

    def __init__(self):
        self._agents = {}

    def register(self, agent: Agent):
        """Register a new agent."""

        if agent.id in self._agents:
            raise ValueError(f"Agent '{agent.id}' is already registered.")

        self._agents[agent.id] = agent

    def unregister(self, agent_id: str):
        """Remove an agent."""

        if agent_id in self._agents:
            del self._agents[agent_id]

    def get(self, agent_id: str):
        """Return an agent by its ID."""

        return self._agents.get(agent_id)

    def exists(self, agent_id: str):
        """Check whether an agent is registered."""

        return agent_id in self._agents

    def list_agents(self):
        """Return all registered agents."""

        return list(self._agents.values())

    def start(self, agent_id: str):
        """Start an agent."""

        agent = self.get(agent_id)

        if agent:
            agent.start()

    def stop(self, agent_id: str):
        """Stop an agent."""

        agent = self.get(agent_id)

        if agent:
            agent.stop()

    def execute(self, agent_id: str, task):
        """Assign a task to an agent."""

        agent = self.get(agent_id)

        if agent:
            agent.execute(task)

    def info(self):
        """Return information about all registered agents."""

        return {
            "count": len(self._agents),
            "agents": [
                agent.info()
                for agent in self._agents.values()
            ]
        }