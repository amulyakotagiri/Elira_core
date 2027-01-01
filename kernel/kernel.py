from kernel.state import KernelState
from workspace.workspace_manager import WorkspaceManager
from services.logger.logger import Logger
from services.registry.registry import ServiceRegistry
from services.event_bus.event_bus import EventBus
from agents.base.agent_manager import AgentManager
from tools.base.tool_manager import ToolManager
from tools.filesystem.filesystem_tool import FilesystemTool
from providers.model_router import ModelRouter
from providers.ollama import OllamaProvider
from memory.shared_memory import SharedMemory
from agents.personal.personal_agent import PersonalAgent
from agents.technical.technical_engineer import TechnicalEngineer
from agents.creative.creative_agent import CreativeAgent
from agents.finance.personal_finance_agent import PersonalFinanceAgent
from agents.finance.corporate_finance_agent import CorporateFinanceAgent
from agents.business.strategy_agent import StrategyAgent
from agents.business.marketing_agent import MarketingAgent
from agents.business.sales_agent import SalesAgent
from agents.planning.planning_agent import PlanningAgent
from agents.research.research_agent import ResearchAgent
from kernel.agent_router import AgentRouter
from kernel.orchestrator import ChiefOrchestrator
from kernel.tenant import TenantManager, PLAN_LIMITS
from providers.groq_provider import GroqProvider


class Kernel:
    """The central runtime of ELIRA Core."""

    def __init__(self):
        self.name = "ELIRA Kernel"
        self.version = "0.1.0"

        self._state = KernelState.STOPPED

        self.registry = ServiceRegistry()

        self.logger = Logger()
        self.event_bus = EventBus()
        self.registry.register(self.logger)
        self.registry.register(self.event_bus)

        self.workspace_manager = WorkspaceManager()
        self.tool_manager = ToolManager()
        self.registry.register(self.workspace_manager)

        self.shared_memory = SharedMemory()
        self.registry.register(self.shared_memory)

        self.agent_manager = AgentManager()

        technical_engineer = TechnicalEngineer(kernel=self)
        creative_director = CreativeAgent(kernel=self)
        personal_agent = PersonalAgent(kernel=self)
        personal_finance_agent = PersonalFinanceAgent(kernel=self)
        corporate_finance_agent = CorporateFinanceAgent(kernel=self)
        strategy_agent = StrategyAgent(kernel=self)
        marketing_agent = MarketingAgent(kernel=self)
        sales_agent = SalesAgent(kernel=self)
        planning_agent = PlanningAgent(kernel=self)
        research_agent = ResearchAgent(kernel=self)

        self.agent_manager.register(technical_engineer)
        self.agent_manager.register(creative_director)
        self.agent_manager.register(personal_agent)
        self.agent_manager.register(personal_finance_agent)
        self.agent_manager.register(corporate_finance_agent)
        self.agent_manager.register(strategy_agent)
        self.agent_manager.register(marketing_agent)
        self.agent_manager.register(sales_agent)
        self.agent_manager.register(planning_agent)
        self.agent_manager.register(research_agent)

        self.registry.register(self.agent_manager)
        self.registry.register(self.tool_manager)

        self.filesystem_tool = FilesystemTool()
        self.tool_manager.register(self.filesystem_tool)

        self.model_router = ModelRouter()
        self.model_router.register_chain(
            "coding",
            [
                GroqProvider(model="openai/gpt-oss-120b"),
                OllamaProvider(model="mistral"),
            ],
        )

        self.memory = creative_director.director.memory
        self.registry.register(self.memory)
        self.registry.register(self.model_router)

        self.router = AgentRouter(self.agent_manager, embedder=self.memory.embedder)
        self.orchestrator = ChiefOrchestrator(self, self.router, max_steps=3)

    def start(self):
        if self._state == KernelState.RUNNING:
            self.logger.warning("Kernel is already running.")
            return

        self._state = KernelState.STARTING

        self.logger.start()
        self.event_bus.start()

        self.logger.info("Starting ELIRA Kernel...")

        self._state = KernelState.RUNNING

        self.logger.info("ELIRA Kernel is running.")

    def status(self):
        """Return the current state of the kernel."""
        return self._state

    def stop(self):
        if self._state == KernelState.STOPPED:
            self.logger.warning("Kernel is already stopped.")
            return

        self._state = KernelState.STOPPING

        self.logger.info("Stopping ELIRA Kernel...")

        self.event_bus.stop()
        self.logger.stop()

        self._state = KernelState.STOPPED

    def info(self):
        return {
            "name": self.name,
            "version": self.version,
            "state": self._state.value,
            "services": [
                service.__name__
                for service in self.registry.list_services()
            ],
        }
