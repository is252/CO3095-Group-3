from source.task import Task

tasks = [
    {
        "task_id": 1,
        "project_id": 1,
        "name": "Develop Login",
        "status": "To Do",
        "dependencies": [],
        "assigned_member": 1
    }
]

task_manager = Task(tasks=tasks)

print("Initial status:", tasks[0]["status"])

task_manager.update_task_status(1, "In Progress")

print("Updated status:", tasks[0]["status"])

task_manager.update_task_status(1, "Completed")

print("Final status:", tasks[0]["status"])