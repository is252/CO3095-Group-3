from datetime import date, datetime
import math


class Task:
    def __init__(self, tasks = None, team_members = None, projects = None):
        self.tasks = tasks if tasks is not None else []
        self.team_members = (team_members if team_members is not None else [])
        self.projects = projects if projects is not None else[]

    #US08 - task assignment
    def assign_task(self, task_id, member_id):
        #validating the task ID
        if isinstance(task_id, bool) or not isinstance(task_id, int):
            raise ValueError("Invalid task ID")
        if task_id <= 0:
            raise ValueError("Invalid task ID")

        #validating the team member ID
        if isinstance(member_id, bool) or not isinstance(member_id, int):
            raise ValueError("Invalid task ID")
        if member_id <= 0:
            raise ValueError("Invalid member ID")

        #finding the task
        selected_task = None
        for task in self.tasks:
            if task["task_id"] == task_id:
                selected_task = task
                break
        if selected_task is None:
            raise ValueError("Task doesn't exist")

        #finding the team meber
        selected_member = None
        for member in self.team_members:
            if member["member_id"] == member_id:
                selected_member = member
                break
        if selected_member is None:
            raise ValueError("Team member doesn't exist")

        #checking project membership
        if selected_task["project_id"] not in selected_member["project_ids"]:
            raise ValueError("Team member doesn't belong to this project")

        #checing member availability
        if not selected_member["available"]:
            raise ValueError("Team member isn't available")

        #checking status
        if selected_task["status"] == "Completed":
            raise ValueError("Cannot assign tasks that have been completed")

        #checking if the task is already assigned
        if selected_task["assigned_member"] is not None:
            raise ValueError("This task is already assigned")

        #checking the rquired skills
        for skill in selected_task["required_skills"]:
            if skill not in selected_member["skills"]:
                raise ValueError("Team member doesn't have the skills needed")

        #calculating the current workload
        current_workload= 0
        for task in self.tasks:
            if task["assigned_member"] == member_id:
                if task ["status"] != "Completed":
                    current_workload += task["estimated_hours"]

        #calcutlating the workload after the assignment
        new_workload = current_workload + selected_task["estimated_hours"]

        #checking the workload capcity
        if new_workload > selected_member["available_hours"]:
            raise ValueError("Team members workload capacity has been exceeded")

        #assigning the task
        selected_task["assigned_member"] = member_id
        return selected_task

    #US09: task status management
    def update_task_status(self, task_id, new_status):
        #validating the task ID
        if isinstance(task_id, bool) or not isinstance(task_id, int):
            raise ValueError("Ivalid task ID")
        if task_id <= 0:
            raise ValueError("Invalid task ID")

        #validating new statuses
        if new_status not in ["To Do", "In Progress", "Completed"]:
            raise ValueError("Invalid task status")

        #finding the task
        selected_task = None
        for task in self.tasks:
            if task["task_id"] == task_id:
                selected_task = task
                break
        if selected_task is None:
            raise ValueError("Task doesn't exist")

        #get the current status
        current_status = selected_task["status"]

        #checking valid status transitions
        valid_transition = {"To Do": ["In Progress"], "In Progress": ["Completed"], "Completed": []}
        if new_status not in valid_transition[current_status]:
            raise ValueError("Invalid status transition")

        #checking the task dependencies
        for dependency_id in selected_task["dependencies"]:
            dependency_task = None
            for task in self.tasks:
                if task["task_id"] == dependency_id:
                    dependency_task = task
                    break

            if dependency_task is None:
                raise ValueError("Task doesn't exist")
            if dependency_task["status"] != "Completed":
                raise ValueError("Task dependencies aren't finished")

        #checking the completion requirements
        if new_status == "Completed":
            if selected_task["assigned_member"] is None:
                raise ValueError("Task doesn't have an assigned member")

        #updating the task status
        selected_task["status"] = new_status
        return selected_task


    #US10: task search
    def search_tasks(self, keyword = None, priority = None, status = None, assigned_member = None, deadline = None, sort_by = None, descending = False):
        #setting the search options
        Valid_priorities = ("Low", "Medium", "High")
        Valid_statuses = ("To Do", "In Progress", "Completed")
        Valid_sort_fields = ("name", "priority", "status", "deadline", "estimated_hours")

        #validating the krywords
        if keyword is not None:
            if not isinstance(keyword, str):
                raise ValueError("Keyword has to be in text format")
            keyword = keyword.strip().casefold()

        #validating the priority
        if priority is not None:
            if priority not in Valid_priorities:
                raise ValueError("Invalid priority")

        #validating the status
        if status is not None:
            if status not in Valid_statuses:
                raise ValueError("Invalid status")

        #validating the assigned member
        if assigned_member is not None:
            if type(assigned_member) is not int or assigned_member <= 0:
                raise ValueError("Invalid member ID")

        #validating the deadline
        date_format = "%d/%m/%Y"
        if deadline is not None:
            try:
                parsed_date = datetime.strptime(deadline, date_format).date()
                if parsed_date.strftime(date_format) != deadline:
                    raise ValueError("this is an invalid format")
            except (ValueError, TypeError):
                raise ValueError("this deadline format doesn't work")

        #validating the sorting field
        if sort_by is not None:
            if sort_by not in Valid_sort_fields:
                raise ValueError("Invalid sorting field")

        #validating the sorting order
        if not isinstance(descending, bool):
            raise ValueError("the descending has to be boolean")

        #making a list to keep the search results in
        results = []

        #searching through the tasks
        for task in self.tasks:
            #checking the keyword
            if keyword is not None:
                name = task["name"].casefold()
                description = task.get("description", "").casefold()
                if keyword not in name and keyword not in description:
                    continue

            #checking the priority
            if priority is not None:
                if task["priority"] != priority:
                    continue

            #checking the status
            if status is not None:
                if task["status"] != status:
                    continue

            #checking the assigned member
            if assigned_member is not None:
                if task["assigned_member"] != assigned_member:
                    continue

            #chexking the deadline
            if deadline is not None:
                if task["deadline"] != deadline:
                    continue

            #adding the tasks to the results
            results.append(task)

        #sorting the results by its priotiry
        if sort_by == "priority":
            priority_order = {"Low": 1, "Medium": 2, "High": 3}
            results.sort(key = lambda task: priority_order[task["priority"]], reverse = descending)

        #sorting the results by name
        elif sort_by == "name":
            results.sort( key = lambda task: task["name"].casefold(), reverse = descending)

        #sorting the results by the deadline
        elif sort_by == "deadline":
            results.sort(key = lambda task: datetime.strptime(task["deadline"], date_format), reverse = descending)

        #sorting the results by other fields
        elif sort_by is not None:
            results.sort(key = lambda task: task[sort_by], reverse = descending)
        return results

    #US07: task creation
    def create_task(self, project_id, name, description, priority, deadline, estimated_hours, required_skills, dependencies):
        #validating the project ID
        if type(project_id) is not int or project_id <= 0:
            raise ValueError("Invalid project ID.")

        #findfing the project thats been chosen
        selected_project = None
        for project in self.projects:
            if project["project_id"] == project_id:
                selected_project = project
                break

        #checking the project actually exists
        if selected_project is None:
            raise ValueError("Project does not exist.")

        #checking if the project is active
        if selected_project["status"] != "Active":
            raise ValueError("Project is not active.")

        #validating the tasks name
        if not isinstance(name, str):
            raise ValueError("Task name must be text.")
        name = name.strip()
        if len(name) < 3 or len(name) > 100:
            raise ValueError("Task name must contain 3 to 100 characters.")

        #validating the task description
        if not isinstance(description, str):
            raise ValueError("Description must be text.")
        description = description.strip()
        if len(description) == 0 or len(description) > 500:
            raise ValueError("Description must contain 1 to 500 characters.")

        #checking for tasks with the same name
        for task in self.tasks:
            if (task["project_id"] == project_id and task["name"].casefold() == name.casefold()):
                raise ValueError("Task name already exists.")

        #validating the task priority
        if priority not in ("Low", "Medium", "High"):
            raise ValueError("Invalid task priority.")

        #validating the deadline
        date_format = "%d/%m/%Y"
        try:
            task_deadline = datetime.strptime(deadline, date_format).date()
            if task_deadline.strftime(date_format) != deadline:
                raise ValueError("Invalid deadline format.")

        except (ValueError, TypeError):
            raise ValueError("the deadline has to be in a dd/mm/yyyy format")

        #getting the project start and end dates
        project_start= datetime.strptime(selected_project["start_date"], date_format).date()
        project_end = datetime.strptime(selected_project["end_date"], date_format).date()

        #checking that the deadline is in the project timeframe
        if task_deadline < project_start:
            raise ValueError("the deadline if before th estart date")
        if task_deadline > project_end:
            raise ValueError("the deadline is after the end date")

        #validating the extimated hours
        if isinstance(estimated_hours, bool):
            raise ValueError("Estimated hours must be numeric.")
        if not isinstance(estimated_hours, (int, float)):
            raise ValueError("Estimated hours must be numeric.")
        if estimated_hours <= 0 or estimated_hours > 1000:
            raise ValueError("Estimated hours must be greater than 0 ""and no more than 1000.")
        if not math.isfinite(estimated_hours):
            raise ValueError("Estimated hours must be finite.")

        #validating the required skills
        if not isinstance(required_skills, list):
            raise ValueError("Required skills must be a list.")
        for skill in required_skills:
            if not isinstance(skill, str) or not skill.strip():
                raise ValueError("Invalid required skill.")

        #validating the dependencies
        if not isinstance(dependencies, list):
            raise ValueError("Dependencies must be a list.")
        checked_dependencies = []
        for dependency_id in dependencies:
            #making sure that the dependency ID is valid
            if type(dependency_id) is not int or dependency_id <= 0:
                raise ValueError("Invalid dependency ID.")
            #checking if there are mutlple of the same dependencies
            if dependency_id in checked_dependencies:
                raise ValueError("Duplicate dependency.")

            dependency_found = False
            #checking that the dependency actually exists in the project
            for task in self.tasks:
                if (task["task_id"] == dependency_id
                        and task["project_id"] == project_id):
                    dependency_found = True
                    break
            if not dependency_found:
                raise ValueError("Dependency does not exist in this project.")
            checked_dependencies.append(dependency_id)

        #making a unique task ID
        task_id = 1
        for task in self.tasks:
            if task["task_id"] >= task_id:
                task_id = task["task_id"] + 1

        #making a new task
        new_task = {"task_id": task_id, "project_id": project_id, "name": name, "description": description, "priority": priority, "deadline": deadline, "estimated_hours": estimated_hours, "required_skills": [skill.strip() for skill in required_skills], "dependencies": checked_dependencies, "status": "To Do", "assigned_member": None, "subtasks": []}

        #adding the new task to the task list
        self.tasks.append(new_task)
        return new_task

    #US12: overdue task detection
    def detect_overdue_tasks(self):
        #getting the current date
        current_date = date.today()
        date_format = "%d/%m/%Y"
        overdue_tasks = []

        #checking each of the tasks
        for task in self.tasks:
            task_deadline = datetime.strptime(task["deadline"], date_format).date()
            #checking if the task is overdue and not finished
            if task_deadline < current_date and task["status"] != "Completed":
                overdue_tasks.append(task)
                print("task added to the overdue list")
        return overdue_tasks

    #US24: subtask creation
    def create_subtask(self, parent_task_id, name, description):
        #validating the task ID
        if type(parent_task_id) is not int or parent_task_id <= 0:
            raise ValueError("this is an invalid task ID")

        #finding the parent task
        parent_task = None
        for task in self.tasks:
            if task["task_id"] == parent_task_id:
                parent_task = task
                break

        #checking the parent task exists
        if parent_task is None:
            raise ValueError("the parent task doesn't exist")
        name = name.strip()
        if len(name) < 3 or len(name) > 100:
            raise ValueError("the subtask has to be between 3 to 100 characters")

        #validating thr subtask description
        if not isinstance(description, str):
            raise ValueError("the description has to be in a text format")
        description = description.strip()
        if len(description) == 0 or len(description) > 500:
            raise ValueError("the description has to be between 1 to 500 characters")

        #creating a subtask list if there isnt one
        if "subtasks" not in parent_task:
            parent_task["subtasks"] = []

        #checking for a duplicate name
        for subtask in parent_task["subtasks"]:
            if subtask["name"].casefold() == name.casefold():
                raise ValueError("this name already exists")

        #making a subtask ID
        subtask_id = 1
        for subtask in parent_task["subtasks"]:
            if subtask["subtask_id"] >= subtask_id:
                subtask_id = subtask["subtask_id"] + 1

        #makig the new subtask
        new_subtask = {"subtask_id": subtask_id, "parent_task_id": parent_task_id, "name": name, "description": description, "status": "To Do"}

        #adding the subtask to the parent task
        parent_task["subtasks"].append(new_subtask)
        return new_subtask

    #US24: updating the subtask
    def update_subtask(self, parent_task_id, subtask_id, name = None, description = None, status = None):
        #validating the parent task ID
        if type(parent_task_id) is not int or parent_task_id <= 0:
            raise ValueError("this is an invalid task ID")
        #validating the subtask ID
        if type(subtask_id) is not int or subtask_id <= 0:
            raise ValueError("the subtask ID is invalid")

        #finding the parent task
        parent_task = None
        for task in self.tasks:
            if task["task_id"] == parent_task_id:
                parent_task = task
                break
        if parent_task is None:
            raise ValueError("the parent task doesn't exist")

        #finding the subtask thats been chosen
        selected_subtask = None
        for subtask in parent_task.get("subtasks", []):
            if subtask["subtask_id"] == subtask_id:
                selected_subtask = subtask
                break
        if selected_subtask is None:
            raise ValueError("this subtask doesnt exist")

        #keeping the existing details if there aren't any changes
        if name is None:
            name = selected_subtask["name"]
        if description is None:
            description = selected_subtask["description"]
        if status is None:
            status = selected_subtask["status"]

        #validating the subtask name
        if not isinstance(name, str):
            raise ValueError("the name has to be in a text format")
        name = name.strip()
        if len(name) < 3 or len(name) > 100:
            raise ValueError("the name has to be between 3 to 100 characters")

        #checking for the same names
        if not isinstance(description, str):
            raise ValueError("the description has to be in a text format")
        description = description.strip()
        if len(description) == 0 or len(description) > 500:
            raise ValueError("the description has to be between 1 to 500 characters")

        #validating the subtask status
        if status not in ("To Do", "In Progress", "Completed"):
            raise ValueError("this is an invalid status")

        #updating the subtask details
        selected_subtask["name"] = name
        selected_subtask["description"] = description
        selected_subtask["status"] = status
        return selected_subtask