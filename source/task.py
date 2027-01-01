from datetime import date
import math


class Task:
    def __init__(self, tasks = None, team_members = None, projects = None):
        self.tasks = tasks if tasks is not None else []
        self.team_members = (team_members if team_members is not None else [])
        self.projects = projects if projects is not None else[]

    #US08 - task assignment
    def assign_task(self, task_id, member_id):
        selected_task = None
        Selected_member = None

        for task in self.tasks:
            raise ValueError("Taske doesn't exist")

        for member in self.team_members:
            if member["member_id"] == member_id:
                selected_member = member
                break

        if selected_member is None:
            raise ValueError("Team member doesn't exist")

        if selected_task["project_id"] not in selected_member["project_ids"]:
            raise ValueError("Team member doesn't belong in this project")

        if not selected_member["available"]:
            raise ValueError("Team member isn't available")

        if selected_task["status"] == "Completed":
            raise ValueError("Cannot assign tasks that have been completed")

        if selected_task["assigned_member"] is not None:
            raise ValueError("This task is already assigned")

        for skill in selected_task["required_skills"]:
            if skill not in selected_member["skills"]:
                raise ValueError("The team member doesnt have these skills")

        current_workload = 0

        for task in self.tasks:
            if ( task["assigned_member"] == member_id and task["status"] != "Completed"):
                current_workload += task["estimated_hours"]

        remaining_capacity = (selected_member["available_hours"] - current_workload)

        if selected_task["estimated_hours2"] > remaining_capacity:
            raise ValueError("Assignment is over the working capacity")

        selected_task["assigned_mamber"] = member_id

        return selected_task

    #US10 - task search
    def search_tasks(self, keyword = None, priority = None, status = None, assigned_member = None, deadline = None, sort_by = None, descending = False):

        Valid_priorities = ("Low", "Medium", "High")

        Valid_statuses = ("To Do", "In Progress", "Completed")

        Valid_sort_fields = ("name", "priority", "status", "deadline", "estimated_hours")

        if keyword is not None:
            if not isinstance(keyword, str):
                raise ValueError("Keyword has to be in text format")

            keyword = keyword.strip().casefold()

        if priority is not None:
            if priority not in Valid_priorities:
                raise ValueError("Invalid priority")

        if status is not None:
            if status not in Valid_statuses:
                raise ValueError("Invalid status")

        if assigned_member is not None:
            if type(assigned_member) is not int or assigned_member <= 0:
                raise ValueError("Invalid member ID")

        if deadline is not None:
            try:
                parsed_date = date.fromisoformat(deadline)

                if parsed_date.isoformat() != deadline:
                    raise ValueError("Invalid date format")

            except (ValueError, TypeError):
                raise ValueError("Invalid deadline format")

        if sort_by is not None:
            if sort_by not in Valid_sort_fields:
                raise ValueError("Invalid sorting field")

        if not isinstance(descending, bool):
            raise ValueError("the descending has to be boolean")

        results = []

        for task in self.tasks:

            if keyword is not None:
                name = task["name"].casefold()
                description = task.get("description", "").casefold()

                if keyword not in name and keyword not in description:
                    continue

            if priority is not None:
                if task["priority"] != priority:
                    continue

            if status is not None:
                if task["status"] != status:
                    continue

            if assigned_member is not None:
                if task["assigned_member"] != assigned_member:
                    continue

            if deadline is not None:
                if task["deadline"] != deadline:
                    continue

            results.append(task)

        if sort_by == "priority":
            priority_order = {
                "Low": 1,
                "Medium": 2,
                "High": 3
            }

            results.sort(key = lambda task: priority_order[task["priority"]], reverse = descending)

        elif sort_by == "name":
            results.sort( key = lambda task: task["name"].casefold(), reverse = descending)

        elif sort_by is not None:
            results.sort(key = lambda task: task[sort_by], reverse = descending)

        return results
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


    #USER STORY 13 - TaskDependencyManagement

    # US13 - Find a task by ID
    def _find_task(self, task_id):
        if type(task_id) is not int or task_id <= 0:
            raise ValueError("Invalid task ID.")

        for task in self.tasks:
            if task["task_id"] == task_id:
                return task

        raise ValueError("Task does not exist.")

    # US13 - Check for circular dependencies
    def _would_create_cycle(self, task_id, dependency_id):
        stack = [dependency_id]
        visited = set()

        while stack:
            current_id = stack.pop()

            if current_id == task_id:
                return True

            if current_id in visited:
                continue

            visited.add(current_id)

            current_task = self._find_task(current_id)
            stack.extend(current_task["dependencies"])

        return False

    # US13 - Add a dependency
    def add_dependency(self, task_id, dependency_id):
        task = self._find_task(task_id)
        dependency = self._find_task(dependency_id)

        if task_id == dependency_id:
            raise ValueError("A task cannot depend on itself.")

        if task["project_id"] != dependency["project_id"]:
            raise ValueError("Dependencies must belong to the same project.")

        if dependency_id in task["dependencies"]:
            raise ValueError("Dependency already exists.")

        if self._would_create_cycle(task_id, dependency_id):
            raise ValueError("Circular dependency detected.")

        if task["status"] != "To Do" and dependency["status"] != "Completed":
            raise ValueError("Started tasks require completed dependencies.")

        task["dependencies"].append(dependency_id)

        return task




    # US13 - Remove a dependency
    def remove_dependency(self, task_id, dependency_id):
        task = self._find_task(task_id)

        if type(dependency_id) is not int or dependency_id <= 0:
            raise ValueError("Invalid dependency ID.")

        if dependency_id not in task["dependencies"]:
            raise ValueError("Dependency does not exist.")

        task["dependencies"].remove(dependency_id)

        return task

    # US13 - View a task's dependencies
    def get_dependencies(self, task_id):
        task = self._find_task(task_id)

        return task["dependencies"].copy()
