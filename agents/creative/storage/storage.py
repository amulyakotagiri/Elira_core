from abc import ABC, abstractmethod


class Storage(ABC):
    """
    Base storage interface for ELIRA.
    """

    @abstractmethod
    def save(self, path: str, data):
        """
        Save data.
        """
        pass

    @abstractmethod
    def load(self, path: str):
        """
        Load data.
        """
        pass

    @abstractmethod
    def exists(self, path: str) -> bool:
        """
        Returns True if data exists.
        """
        pass

    @abstractmethod
    def delete(self, path: str):
        """
        Delete stored data.
        """
        pass