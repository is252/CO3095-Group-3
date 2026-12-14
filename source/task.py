from datetime import date
import math


class Task:
    def __init__(self, tasks = None, team_members = None, projects = None):
        self.tasks = tasks if tasks is not None else []
        self.team_members = (team_members if team_members is not None else [])
        self.projects = projects if projects is not None else[]

    #US07: task creation
    def create_task(self, project_id, name, description,
                    priority, deadline, estimated_hours,
                    required_skills, dependencies):

        if type(project_id) is not int or project_id <= 0:
            raise ValueError("Invalid project ID.")

        selected_project = None

        for project in self.projects:
            if project["project_id"] == project_id:
                selected_project = project
                break

        if selected_project is None:
            raise ValueError("Project does not exist.")

        if selected_project["status"] != "Active":
            raise ValueError("Project is not active.")

        if not isinstance(name, str):
            raise ValueError("Task name must be text.")

        name = name.strip()

        if len(name) < 3 or len(name) > 100:
            raise ValueError(
                "Task name must contain 3 to 100 characters."
            )

        if not isinstance(description, str):
            raise ValueError("Description must be text.")

        description = description.strip()

        if len(description) == 0 or len(description) > 500:
            raise ValueError(
                "Description must contain 1 to 500 characters."
            )

        for task in self.tasks:
            if (task["project_id"] == project_id
                    and task["name"].casefold() == name.casefold()):
                raise ValueError("Task name already exists.")

        if priority not in ("Low", "Medium", "High"):
            raise ValueError("Invalid task priority.")

        try:
            task_deadline = date.fromisoformat(deadline)

            if task_deadline.isoformat() != deadline:
                raise ValueError("Invalid date format.")

        except (ValueError, TypeError):
            raise ValueError("Deadline must use YYYY-MM-DD format.")

        project_start = date.fromisoformat(
            selected_project["start_date"]
        )

        project_end = date.fromisoformat(
            selected_project["end_date"]
        )

        if task_deadline < project_start:
            raise ValueError("Deadline is before project start.")

        if task_deadline > project_end:
            raise ValueError("Deadline is after project end.")

        if isinstance(estimated_hours, bool):
            raise ValueError("Estimated hours must be numeric.")

        if not isinstance(estimated_hours, (int, float)):
            raise ValueError("Estimated hours must be numeric.")

        if estimated_hours <= 0 or estimated_hours > 1000:
            raise ValueError("Estimated hours must be greater than 0 ""and no more than 1000.")

        if not math.isfinite(estimated_hours):
            raise ValueError("Estimated hours must be finite.")

        if not isinstance(required_skills, list):
            raise ValueError("Required skills must be a list.")

        for skill in required_skills:
            if not isinstance(skill, str) or not skill.strip():
                raise ValueError("Invalid required skill.")

        if not isinstance(dependencies, list):
            raise ValueError("Dependencies must be a list.")

        checked_dependencies = []

        for dependency_id in dependencies:

            if type(dependency_id) is not int or dependency_id <= 0:
                raise ValueError("Invalid dependency ID.")

            if dependency_id in checked_dependencies:
                raise ValueError("Duplicate dependency.")

            dependency_found = False

            for task in self.tasks:
                if (task["task_id"] == dependency_id
                        and task["project_id"] == project_id):
                    dependency_found = True
                    break

            if not dependency_found:
                raise ValueError("Dependency does not exist in this project.")

            checked_dependencies.append(dependency_id)

        task_id = 1

        for task in self.tasks:
            if task["task_id"] >= task_id:
                task_id = task["task_id"] + 1

        new_task = {
            "task_id": task_id,
            "project_id": project_id,
            "name": name,
            "description": description,
            "priority": priority,
            "deadline": deadline,
            "estimated_hours": estimated_hours,
            "required_skills": [
                 skill.strip() for skill in required_skills
            ],
            "dependencies": checked_dependencies,
            "status": "To Do",
            "assigned_member": None
        }

        self.tasks.append(new_task)

        return new_task