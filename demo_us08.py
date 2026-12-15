from source.task import Task

tasks = [
    {
        "task_id": 1,
        "project_id": 1,
        "name": "Develop Login",
        "estimated_hours": 8,
        "required_skills": ["Python"],
        "status": "To Do",
        "assigned_member": None
    }
]

team_members = [
    {
        "member_id": 1,
        "name": "John Smith",
        "project_ids": [1],
        "available": True,
        "skills": ["Python", "Testing"],
        "available_hours": 40
    }
]

task_manager = Task(
    tasks=tasks,
    team_members=team_members
)

print("Before assignment:", tasks[0]["assigned_member"])

task_manager.assign_task(1, 1)

print("After assignment:", tasks[0]["assigned_member"])