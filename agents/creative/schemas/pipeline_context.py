from dataclasses import dataclass
from typing import Optional

from context.project_context import ProjectContext
from ai.response import AIResponse


@dataclass
class PipelineContext:

    user_request: str

    project: str

    project_context: Optional[ProjectContext] = None

    prompt: Optional[str] = None

    response: Optional[AIResponse] = None

    style_report: Optional[dict] = None

    continuity_report: Optional[dict] = None

    editing: Optional[dict] = None

    documentation: Optional[list] = None