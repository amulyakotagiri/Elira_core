from abc import ABC, abstractmethod


class BaseService(ABC):
    """Base class for all ELIRA runtime services."""

    @abstractmethod
    def start(self):
        """Start the service."""
        pass

    @abstractmethod
    def stop(self):
        """Stop the service."""
        pass

    @abstractmethod
    def status(self):
        """Return the current service status."""
        pass