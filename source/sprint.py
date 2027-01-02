# US11 - Sprint Planning -
# allows project managers to create sprints and allocate existing tasks to those sprints.

from datetime import date


class Sprint:

    def __init__(self, sprints=None, projects=None, tasks=None):
        self.sprints = sprints if sprints is not None else []
        self.projects = projects if projects is not None else []
        self.tasks = tasks if tasks is not None else []

    # Create a new sprint for an existing project.
    def create_sprint(self, project_id, name, start_date, end_date):


        #  Make sure the project ID is a positive integer.
        if type(project_id) is not int or project_id <= 0:
            raise ValueError("Invalid project ID.")

        #  Search the project list for the ID provided by the user.
        selected_project = None

        for project in self.projects:
            if project["project_id"] == project_id:
                selected_project = project
                break

        if selected_project is None:
            raise ValueError("Project does not exist.")

        if selected_project["status"] != "Active":
            raise ValueError("Project is not active.")

        # Make sure the sprint name is a string and is not empty.
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Sprint name cannot be empty.")

        name = name.strip()

        # Check whether the project already has a sprint with the same name.
        for sprint in self.sprints:
            if (sprint["project_id"] == project_id
                    and sprint["name"].casefold() == name.casefold()):
                raise ValueError("Sprint name already exists.")

        # Check that both sprint dates are valid and follow the YYYY-MM-DD format.
        try:
            start = date.fromisoformat(start_date)
            end = date.fromisoformat(end_date)

            if start.isoformat() != start_date:
                raise ValueError("Invalid start date.")

            if end.isoformat() != end_date:
                raise ValueError("Invalid end date.")

        except (ValueError, TypeError):
            raise ValueError("Dates must use YYYY-MM-DD format.")

        if end < start:
            raise ValueError("End date cannot be before start date.")

        # Make sure the sprint starts and ends within the project's scheduled dates.
        project_start = date.fromisoformat(
            selected_project["start_date"]
        )

        project_end = date.fromisoformat(
            selected_project["end_date"]
        )

        if start < project_start or end > project_end:
            raise ValueError("Sprint must be within project dates.")

        # Generate a unique sprint ID by adding 1 to the highest existing ID.
        # If no sprints exist, start at 1.
        sprint_id = max(
            (sprint["sprint_id"] for sprint in self.sprints),
            default=0
        ) + 1

        # Create a dictionary to store the new sprint's details,
        # with an empty list for tasks to be allocated later.
        new_sprint = {
            "sprint_id": sprint_id,
            "project_id": project_id,
            "name": name,
            "start_date": start_date,
            "end_date": end_date,
            "task_ids": []
        }

        self.sprints.append(new_sprint)

        return new_sprint

    # Assign an existing task to a sprint within the same project.
    def allocate_task(self, sprint_id, task_id):

        # Validate IDs
        if type(sprint_id) is not int or sprint_id <= 0:
            raise ValueError("Invalid sprint ID.")

        if type(task_id) is not int or task_id <= 0:
            raise ValueError("Invalid task ID.")

        # Find sprint
        selected_sprint = None

        for sprint in self.sprints:
            if sprint["sprint_id"] == sprint_id:
                selected_sprint = sprint
                break

        if selected_sprint is None:
            raise ValueError("Sprint does not exist.")

        # Find task
        selected_task = None

        for task in self.tasks:
            if task["task_id"] == task_id:
                selected_task = task
                break

        if selected_task is None:
            raise ValueError("Task does not exist.")

        # Check project compatibility
        if selected_task["project_id"] != selected_sprint["project_id"]:
            raise ValueError("Task belongs to a different project.")

        # Prevent allocation of completed tasks
        if selected_task["status"] == "Completed":
            raise ValueError("Completed tasks cannot be allocated.")

        # Prevent duplicate allocation
        for sprint in self.sprints:
            if task_id in sprint["task_ids"]:
                raise ValueError("Task is already allocated to a sprint.")

        # Allocate task
        selected_sprint["task_ids"].append(task_id)

        return selected_sprint