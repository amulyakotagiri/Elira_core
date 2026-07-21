from pathlib import Path

from sympy import content

from sympy import content

from tools.base.tool import Tool




class FilesystemTool(Tool):
    """Provides safe access to the local filesystem."""

    def __init__(self):
        super().__init__(
            name="filesystem",
            description="Read and write files safely."
        )

    def read_file(self, path: str):
        """Read a text file."""

        file = Path(path)

        if not file.exists():
            raise FileNotFoundError(path)

        return file.read_text(encoding="utf-8")
    
    def write_file(self, path: str, content: str):
        """Write text to a file."""

        file = Path(path)

        file.write_text(
            content,
            encoding="utf-8"
        )

        return True