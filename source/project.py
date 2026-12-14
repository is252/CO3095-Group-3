from datetime import date
import math


class Project:

    def __init__(self):
        self.projects = []
        self.bookmarks = []
        self.history = []

    # US03 - Project Creation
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

        return project