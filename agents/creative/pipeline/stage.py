from dataclasses import dataclass
from typing import Callable, Any


@dataclass
class PipelineStage:
    """
    Represents one stage in the execution pipeline.
    """

    name: str

    action: Callable[..., Any]