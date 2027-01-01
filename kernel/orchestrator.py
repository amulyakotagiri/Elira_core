from __future__ import annotations

from dataclasses import dataclass, field

from kernel.security import SecurityGuard


@dataclass
class ExecutionStep:
    agent_name: str
    task: str
    output: str = ""


@dataclass
class OrchestrationResult:
    query: str
    steps: list[ExecutionStep] = field(default_factory=list)
    final_output: str = ""


class ChiefOrchestrator:
    """
    Deterministic hub-and-spoke orchestrator for ELIRA.
    - Enforces SecurityGuard checks (rate limit, prompt length, secret redaction,
      agent allowlist) before executing any agent.
    - Agents never talk directly to each other (no infinite loops / chatter).
    - Single-agent requests run directly via RRF + MRF AgentRouter.
    - Multi-agent requests run sequentially up to max_steps, passing only
      previous outputs as read-only context.
    """

    def __init__(
        self,
        kernel,
        router,
        max_steps: int = 3,
        security: SecurityGuard | None = None,
    ):
        self.kernel = kernel
        self.router = router
        self.max_steps = max_steps
        self.security = security or SecurityGuard(
            allowed_workspace=r"C:\Users\amuly\Downloads\Elira_core"
        )

    def run(self, query: str, agent_sequence: list[str] | None = None, image_data=None) -> OrchestrationResult:
        # 1. Security checks (fail fast before touching any model or agent)
        self.security.check_rate_limit()
        clean_query = self.security.sanitize_prompt(query)
        result = OrchestrationResult(query=clean_query)

        # 2. Decide & validate execution plan
        registered_names = {
            name for name in [
                "technical_engineer", "creative_director", "personal_agent",
                "personal_finance_agent", "corporate_finance_agent",
                "strategy_agent", "marketing_agent", "sales_agent",
                "planning_agent", "research_agent",
            ]
            if self.kernel.agent_manager.get(name) is not None
        }

        if agent_sequence:
            plan = self.security.validate_agent_sequence(
                agent_sequence, registered_names, self.max_steps
            )
        else:
            primary_agent, _ = self.router.route(clean_query)
            plan = self.security.validate_agent_sequence(
                [primary_agent], registered_names, self.max_steps
            )

        self.kernel.logger.info(
            f"Orchestrator dispatch | agents={plan} | prompt_len={len(clean_query)}"
        )

        # 3. Execute sequentially in strict hub-and-spoke order
        context_log: list[str] = []
        for idx, agent_name in enumerate(plan, start=1):
            agent = self.kernel.agent_manager.get(agent_name)
            if agent is None:
                continue

            if context_log:
                step_task = (
                    f"Original User Request:\n{clean_query}\n\n"
                    f"Prior Specialist Outputs (Read-Only Context):\n"
                    + "\n\n".join(context_log)
                    + "\n\nComplete your specialized part only. Do not repeat prior sections."
                )
            else:
                step_task = clean_query

            raw_output = agent.execute(step_task)
            safe_output = self.security.redact_secrets(raw_output)
            step = ExecutionStep(agent_name=agent_name, task=step_task, output=safe_output)
            result.steps.append(step)
            context_log.append(f"[{idx}. {agent_name}]\n{safe_output}")

        # 4. Synthesize final output
        if len(result.steps) == 1:
            result.final_output = result.steps[0].output
        else:
            result.final_output = "\n\n---\n\n".join(
                f"## {step.agent_name}\n{step.output}" for step in result.steps
            )

        return result
