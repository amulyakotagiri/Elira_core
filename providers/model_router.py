import logging
from typing import Dict, List
from providers.base_provider import BaseProvider

logger = logging.getLogger(__name__)


class ModelRouter:
    """Routes requests through an ordered fallback chain per capability."""

    def __init__(self):
        self.providers: Dict[str, List[BaseProvider]] = {}

    def register(self, capability: str, provider: BaseProvider):
        """Register a single provider (appended to the end of the fallback chain)."""
        self.providers.setdefault(capability, []).append(provider)

    def register_chain(self, capability: str, providers: List[BaseProvider]):
        """Register an explicit ordered list of providers: [primary, fallback1, ...]."""
        self.providers[capability] = list(providers)

    def generate(self, capability: str, prompt: str, image_data=None):
        chain = self.providers.get(capability)
        if not chain:
            raise RuntimeError(f"No provider registered for '{capability}'.")

        last_error = None
        for idx, provider in enumerate(chain):
            name = provider.__class__.__name__
            try:
                return provider.generate(prompt)
            except Exception as exc:
                last_error = exc
                if idx < len(chain) - 1:
                    next_name = chain[idx + 1].__class__.__name__
                    logger.warning(
                        f"[{capability}] {name} failed ({exc}). "
                        f"Falling back to {next_name}..."
                    )
                else:
                    logger.error(
                        f"[{capability}] All providers failed. Last error from {name}: {exc}"
                    )

        raise RuntimeError(
            f"All providers failed for '{capability}'. Last error: {last_error}"
        )
