from datetime import datetime
from email.mime import message

from foundation.base_services import BaseService
from services.logger.log_level import LogLevel


class Logger(BaseService):
    """Central logging service for ELIRA."""
    def __init__(self):
        self._running = False

    def start(self):
        self._running = True
        self.info("Logger service started.")

    def stop(self):
        self._running = False
        self.info("Logger service stopped.")

    def status(self):
        return "RUNNING" if self._running else "STOPPED"
    
    def _log(self, level, message):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{timestamp}] [{level.value}] {message}")

    def debug(self, message):
        self._log(LogLevel.DEBUG, message)

    def info(self, message):
        self._log(LogLevel.INFO, message)

    def warning(self, message):
       self._log(LogLevel.WARNING, message)

    def error(self, message):
        self._log(LogLevel.ERROR, message)

    def critical(self, message):
        self._log(LogLevel.CRITICAL, message)

    