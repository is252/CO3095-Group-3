from datetime import date, datetime
import math

class Project:
    def __init__(self, tasks = None, milestones = None):
        self.projects = []
        self.bookmarks = []
        self.history = []
        self.tasks = tasks if tasks is not None else []
        self.milestones = milestones if milestones is not None else []

    #US03: Project Creation
    def create_project(self, name, budget,
                       start_date, end_date, priority):

        # Validate project name
        if not isinstance(name, str):
            raise ValueError("Project name must be text.")

        name = name.strip()

        if len(name) < 3 or len(name) > 100:
            raise ValueError(
                "Project name must contain 3 to 100 characters."
            )

        if not name[0].isalnum():
            raise ValueError(
                "Project name must begin with a letter or number."
            )

        # Check for duplicate projects
        for project in self.projects:
            if project["name"].casefold() == name.casefold():
                raise ValueError("Project name already exists.")

        # Validate budget
        if isinstance(budget, bool):
            raise ValueError("Budget must be numeric.")

        if not isinstance(budget, (int, float)):
            raise ValueError("Budget must be numeric.")

        if budget < 0 or budget > 1000000:
            raise ValueError(
                "Budget must be between 0 and 1000000."
            )

        if not math.isfinite(budget):
            raise ValueError("Budget must be finite.")

        #validating the project dates
        date_format = "%d/%m/%Y"
        try:
            start = datetime.strptime(start_date, date_format).date()
            end = datetime.strptime(end_date, date_format).date()

            if start.strftime(date_format) != start_date:
                raise ValueError()
            if end.strftime(date_format) != end_date:
                raise ValueError()
        except (ValueError, TypeError):
            raise ValueError("dates have to be in a dd/mm/yyyy format")
        #checking that the end date isn't before the start date
        if end < start:
            raise ValueError("the end date can't be before the start date")

        # Validate priority
        if priority not in ("Low", "Medium", "High"):
            raise ValueError(
                "Priority must be Low, Medium or High."
            )

        # Generate project ID
        project_id = max(
            (project["project_id"] for project in self.projects), default = 0) + 1

        # Create project
        project = {
            "project_id": project_id,
            "name": name,
            "budget": budget,
            "start_date": start_date,
            "end_date": end_date,
            "priority": priority,
            "status": "Active"
        }

        self.projects.append(project)

        return project

    #US04: project management
    def update_project(self, project_id, name = None, budget = None, start_date = None, end_date = None, priority = None):
        #validating the project ID
        if isinstance(project_id, bool) or not isinstance(project_id, int):
            raise ValueError("Invalid project ID")

        if project_id <= 0:
            raise ValueError("Invalid project ID")

        #finding the project
        selected_project = None
        for project in self.projects:
            if project["project_id"] == project_id:
                selected_project = project
                break

        #checking that the project exists
        if selected_project is None:
            raise ValueError("Project doesn't exist")

        #checkign the project status
        if selected_project["status"] != "Active":
            raise ValueError("Only active projects can be updated")

        #keeping the details if there aren't any new changes
        if name is None:
            name = selected_project["name"]

        if budget is None:
            budget = selected_project["budget"]

        if start_date is None:
            start_date = selected_project["start_date"]

        if end_date is None:
            end_date = selected_project["end_date"]

        if priority is None:
            priority = selected_project["priority"]

        #validating the project name
        if not isinstance(name, str):
            raise ValueError("Project name has to be in a text format")
        name = name.strip()
        if len(name) < 3 or len(name) > 100:
            raise ValueError("Project name has to be between 3 to 100 characters")

        if not name[0].isalnum():
            raise ValueError("Project name has to start witha letter or number")

        #checking for duplicate project names
        for project in self.projects:
            if project["project_id"] != project_id:
                if project["name"].casefold() == name.casefold():
                    raise ValueError("Project name already exists")

        #validating the budgets
        if isinstance(budget, bool):
            raise ValueError("Budget has to be in a numeric format")

        if not isinstance(budget, (int, float)):
            raise ValueError("Budget has to be in a numeric format")

        if budget < 0 or budget > 1000000:
            raise ValueError("Budget has to be between 0 and 1000000")

        if not math.isfinite(budget):
            raise ValueError("Budget has to be finite")

        #validating the dates
        date_format = "%d/%m/%Y"

        try:
            start = datetime.strptime(start_date, date_format).date()
            end = datetime.strptime(end_date, date_format).date()
            if start.strftime(date_format) != start_date:
                raise ValueError("this is an invalid date format")
            if end.strftime(date_format) != end_date:
                raise ValueError("this is an invalid date format")
        except (ValueError, TypeError):
            raise ValueError("the dates have to be in a dd/mm/yyyy format")

        #checking that the end date isn't before the start date
        if end < start:
            raise ValueError("The end date can't be before the start date")

        #validating the project priority
        if priority not in ("Low", "Medium", "High"):
            raise ValueError("the priority has to be low, medium or high")

        #checking that the project dates are using the current task deadlines
        for task in self.tasks:
            if task["project_id"] == project_id:
                task_deadline = datetime.strptime(task["deadline"], date_format).date()
                if task_deadline < start or task_deadline > end:
                    raise ValueError("the project dates have to have a deadline")

        #ceckong that the updated project dates have the milestone dates
        for milestone in self.milestones:
            if milestone["project_id"] == project_id:
                milestone_date = datetime.strptime(milestone["target_date"], date_format).date()
                if milestone_date < start or milestone_date > end:
                    raise ValueError("the project dates have to incldude the target dates")

        #updating the project details
        selected_project["name"] = name
        selected_project["budget"] = budget
        selected_project["start_date"] = start_date
        selected_project["end_date"] = end_date
        selected_project["priority"] = priority

    def archive_project(self, project_id):
        #validating the project ID
        if isinstance(project_id, bool) or not isinstance(project_id, int):
            raise ValueError("Invalid project ID")

        if project_id <= 0:
            raise ValueError("Invalid project ID")

        #finding the project
        selected_project = None
        for project in self.projects:
            if project["project_id"] == project_id:
                selected_project = project
                break
        if selected_project is None:
            raise ValueError("Project doesn't exist")

        #checking the project status
        if selected_project["status"] != "Active":
            raise ValueError("Only active projects can be archived")

        #checking for any unfinished tasks
        for task in self.tasks:
            if task["project_id"] == project_id:
                if task["status"] != "Completed":
                    raise ValueError("Project has unfinished tasks")

        #archiving the project
        selected_project["status"] = "Archived"

    def delete_project(self, project_id):
        #validating the project ID
        if isinstance(project_id, bool) or not isinstance(project_id, int):
            raise ValueError("Invalid project ID")
        if project_id <= 0:
            raise ValueError("Invalid project ID")

        #finding the project
        selected_project = None
        for project in self.projects:
            if project["project_id"] == project_id:
                selected_project = project
                break
        #checking that the project exists
        if selected_project is None:
            raise ValueError("Project doesn't exist")

        #checking the project status
        if selected_project["status"] != "Archived":
            raise ValueError("Only archived projects can be deleted")

        #checking for any associated tasks
        for task in self.tasks:
            if task["project_id"] == project_id:
                raise ValueError("Project has associated tasks")

        #checking if the project has milestones
        for milestone in self.milestones:
            if milestone["project_id"] == project_id:
                raise ValueError("the projet has asscoiated milestones")

        #deleting a project
        self.projects.remove(selected_project)

        return selected_project