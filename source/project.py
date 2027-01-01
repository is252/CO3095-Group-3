from datetime import date
import math

class Project:

    def __init__(self, tasks = None):
        self.projects = []
        self.bookmarks = []
        self.history = []
        self.tasks = tasks if tasks is not None else[]

    def record_history(self, project_id, action, user="System"):
        """Record a project modification in the history."""

        if isinstance(project_id, bool) or not isinstance(project_id, int):
            raise ValueError("Invalid project ID.")

        if project_id <= 0:
            raise ValueError("Invalid project ID.")

        if not isinstance(action, str) or not action.strip():
            raise ValueError("Action must be provided.")

        if not isinstance(user, str) or not user.strip():
            raise ValueError("Responsible user must be provided.")

        history_entry = {
            "project_id": project_id,
            "action": action.strip(),
            "date": date.today().isoformat(),
            "user": user.strip()
        }

        self.history.append(history_entry)

        return history_entry

    def get_project_history(self, project_id):
        """Retrieve project history in chronological order."""

        if isinstance(project_id, bool) or not isinstance(project_id, int):
            raise ValueError("Invalid project ID.")

        if project_id <= 0:
            raise ValueError("Invalid project ID.")

        project_history = []

        for entry in self.history:
            if entry["project_id"] == project_id:
                project_history.append(entry.copy())

        project_history.sort(key=lambda entry: entry["date"])

        return project_history

    #US03: Project Creation
    def create_project(self, name, budget,
                       start_date, end_date, priority,  user="System"):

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

        # Validate dates
        try:
            start = date.fromisoformat(start_date)
            end = date.fromisoformat(end_date)

            if start.isoformat() != start_date:
                raise ValueError("Invalid start date.")

            if end.isoformat() != end_date:
                raise ValueError("Invalid end date.")

        except (ValueError, TypeError):
            raise ValueError(
                "Dates must use YYYY-MM-DD format."
            )

        if end < start:
            raise ValueError(
                "End date cannot be earlier than start date."
            )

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

        self.record_history(
            project_id,
            "Project created",
            user
        )

        return project

    #US04: project management
    def update_project(self, project_id, name = None, budget = None, start_date = None, end_date = None, priority = None, user="System"):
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

        #checkign the project status
        if selected_project["status"] != "Active":
            raise ValueError("Only active projects can be updated")

        #retaining existing values if there are no new values provided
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
        try:
            start = date.fromisoformat(start_date)
            end = date.fromisoformat(end_date)

            if start.isoformat() != start_date:
                raise ValueError("Invalid start date")
            if end.isoformat() != end_date:
                raise ValueError("Invalid end date")
        except (ValueError, TypeError):
            raise ValueError("dates have to be in the YYYY-MM-DD format")

        if end < start:
            raise ValueError("End date can't be earlier than the start date")

        #validating the priority
        if priority not in ("Low", "Medium", "High"):
            raise ValueError("Priority has to be low, medium or high")

        #checking the existing task deadlines
        for task in self.tasks:
            if task["project_id"] == project_id:
                deadline = date.fromisoformat(task["deadline"])

                if deadline < start or deadline > end:
                    raise ValueError("Project dates have to include task deadlines")

        #updating the project details
        selected_project["name"] = name
        selected_project["budget"] = budget
        selected_project["start_date"] = start_date
        selected_project["end_date"] = end_date
        selected_project["priority"] = priority

        self.record_history(
            project_id,
            "Project updated",
            user
        )

    def archive_project(self, project_id, user="System"):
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

        self.record_history(
            project_id,
            "Project archived",
            user
        )

    def delete_project(self, project_id, user="System"):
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
        if selected_project["status"] != "Archived":
            raise ValueError("Only archived projects can be deleted")

        #checking for any associated tasks
        for task in self.tasks:
            if task["project_id"] == project_id:
                raise ValueError("Project has associated tasks")

        # Record deletion before removing the project
        self.record_history(
            project_id,
            "Project deleted",
            user
        )

        self.projects.remove(selected_project)

        return selected_project


    # US31: Bookmarks

    def add_bookmark(self, project_id):
        """Bookmark an existing project."""

        if isinstance(project_id, bool) or not isinstance(project_id, int):
            raise ValueError("Invalid project ID.")

        if project_id <= 0:
            raise ValueError("Invalid project ID.")

        selected_project = None

        for project in self.projects:
            if project["project_id"] == project_id:
                selected_project = project
                break

        if selected_project is None:
            raise ValueError("Project does not exist.")

        if project_id in self.bookmarks:
            raise ValueError("Project is already bookmarked.")

        self.bookmarks.append(project_id)

        return selected_project

    def get_bookmarks(self):
        """Retrieve all bookmarked projects."""

        bookmarked_projects = []

        for project in self.projects:
            if project["project_id"] in self.bookmarks:
                bookmarked_projects.append(project.copy())

        return bookmarked_projects

    def remove_bookmark(self, project_id):
        """Remove an existing project bookmark."""

        if isinstance(project_id, bool) or not isinstance(project_id, int):
            raise ValueError("Invalid project ID.")

        if project_id <= 0:
            raise ValueError("Invalid project ID.")

        if project_id not in self.bookmarks:
            raise ValueError("Project is not bookmarked.")

        self.bookmarks.remove(project_id)

        return True