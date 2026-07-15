from foundation.base_services import BaseService

class ServiceRegistry:
    """Stores and manages all runtime services."""

    def __init__(self):
        self._services = {}

    def register(self, service: BaseService):
        """Register a service."""

        service_type = type(service)

        if service_type in self._services:
            raise ValueError(f"{service_type.__name__} is already registered.")

        self._services[service_type] = service

    def get(self, service_type):
        """Return a registered service."""

        if service_type not in self._services:
            raise KeyError(f"{service_type.__name__} is not registered.")

        return self._services[service_type]
    
    def exists(self, service_type):
        """Check whether a service is registered."""

        return service_type in self._services
    
    def unregister(self, service_type):
        """Remove a registered service."""

        if service_type not in self._services:
            raise KeyError(f"{service_type.__name__} is not registered.")

        del self._services[service_type]

    def list_services(self):
        """Return all registered service types."""

        return list(self._services.keys())
    
    