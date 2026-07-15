from enum import Enum


class EventType(Enum):
    """All events that can occur inside ELIRA."""

    # ===== Kernel =====
    SYSTEM_STARTING = "system.starting"
    SYSTEM_STARTED = "system.started"

    SYSTEM_STOPPING = "system.stopping"
    SYSTEM_STOPPED = "system.stopped"

    # ===== Services =====
    SERVICE_REGISTERED = "service.registered"
    SERVICE_STARTED = "service.started"
    SERVICE_STOPPED = "service.stopped"

    # ===== Agents =====
    AGENT_REGISTERED = "agent.registered"
    AGENT_STARTED = "agent.started"
    AGENT_STOPPED = "agent.stopped"

    # ===== Tasks =====
    TASK_CREATED = "task.created"
    TASK_COMPLETED = "task.completed"

    # ===== Meetings =====
    MEETING_STARTED = "meeting.started"
    MEETING_ENDED = "meeting.ended"

    # ===== Memory =====
    MEMORY_CREATED = "memory.created"

    # ===== Planner =====
    SCHEDULE_UPDATED = "schedule.updated"