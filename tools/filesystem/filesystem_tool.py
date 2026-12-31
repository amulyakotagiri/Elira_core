from __future__ import annotations

from pathlib import Path

from kernel.security import SecurityGuard
from tools.base.tool import Tool


class FilesystemTool(Tool):
    """Provides sandboxed access to the local filesystem."""

    def __init__(self, allowed_workspace: str | Path = r"C:\Users\amuly\Downloads\Elira_core"):
        super().__init__(
            name="filesystem",
            description="Read and write files safely inside the ELIRA workspace."
        )
        self.security = SecurityGuard(allowed_workspace=allowed_workspace)

    def read_file(self, path: str) -> str:
        """Read a text file inside the allowed workspace."""
        file = self.security.validate_path(path)
        if not file.exists():
            raise FileNotFoundError(str(file))
        return file.read_text(encoding="utf-8")

    def write_file(self, path: str, content: str) -> bool:
        """Write text to a file inside the allowed workspace."""
        file = self.security.validate_path(path)
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(content, encoding="utf-8")
        return True
