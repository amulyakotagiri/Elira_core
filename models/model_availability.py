import subprocess

from models.base_model import ModelProfile


class ModelAvailability:
    """Detects whether models are available at runtime."""

    def __init__(self):
        self._availability = {}

    def check(self, model: ModelProfile) -> bool:
        """Check whether a model is currently available."""

        if model.local:
            return self._check_local_model(model)

        return self._check_cloud_model(model)

    def _check_local_model(self, model: ModelProfile) -> bool:
        """Check whether a local model is installed."""

        if model.provider == "ollama":
            return self._check_ollama_model(model)

        return False

    def _check_ollama_model(self, model: ModelProfile) -> bool:
        """Check whether an Ollama model is installed."""

        try:
            result = subprocess.run(
                ["ollama", "list"],
                capture_output=True,
                text=True,
                timeout=10,
            )

            if result.returncode != 0:
                return False

            for line in result.stdout.splitlines():
                if line.startswith(model.id):
                    return True

            return False

        except (
            FileNotFoundError,
            subprocess.TimeoutExpired,
        ):
            return False

    def _check_cloud_model(self, model: ModelProfile) -> bool:
        """
        Check whether a cloud model can potentially be used.

        Actual provider authentication will be handled
        by the provider layer later.
        """

        return False

    def is_available(self, model: ModelProfile) -> bool:
        """Return cached availability when available."""

        if model.id not in self._availability:
            self._availability[model.id] = self.check(model)

        return self._availability[model.id]

    def refresh(self, model: ModelProfile) -> bool:
        """Re-check a model's availability."""

        self._availability[model.id] = self.check(model)

        return self._availability[model.id]

    def clear_cache(self):
        """Clear cached availability information."""

        self._availability.clear()