from dataclasses import dataclass, field
from typing import List

from planning.task import Task


@dataclass
class Plan:
    """
    Execution plan produced by the Task Planner.
    """

    tasks: List[Task] = field(default_factory=list)

    def add_task(self, task: Task):
        self.tasks.append(task)

    def __len__(self):
        return len(self.tasks)