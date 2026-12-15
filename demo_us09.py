from source.task import Task

tasks = [
    {
        "task_id": 1,
        "project_id": 1,
        "name": "Design Login",
        "status": "To Do",
        "dependencies": [],
        "assigned_member": 1
    },
    {
        "task_id": 2,
        "project_id": 1,
        "name": "Develop Login",
        "status": "To Do",
        "dependencies": [1],
        "assigned_member": 1
    }
]

task_manager = Task(tasks=tasks)

try:
    task_manager.update_task_status(2, "In Progress")
except ValueError as error:
    print(error)

print("Task 2 status:", tasks[1]["status"])

task_manager.update_task_status(1, "In Progress")
task_manager.update_task_status(1, "Completed")

task_manager.update_task_status(2, "In Progress")

print("Task 1 status:", tasks[0]["status"])
print("Task 2 status:", tasks[1]["status"])

tasks[1]["assigned_member"] = None

try:
    task_manager.update_task_status(2, "Completed")
except ValueError as error:
    print(error)

print("Task 2 status:", tasks[1]["status"])