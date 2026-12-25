from planning.task_planner import TaskPlanner


planner = TaskPlanner()

plan = planner.create_plan(
    "Continue Chapter 5 with more suspense."
)

print()

print("Tasks:", len(plan))

print()

for task in plan.tasks:

    print(task)