from datetime import datetime

class Milestone:
    def __init__(self, projects = None, milestones = None):
        self.projects = projects if projects is not None else []
        self.milestones = milestones if milestones is not None else []

    #US29: milestone creation
    def create_milestone(self, project_id, name, description, target_date):
        #validating the projects ID
        if type(project_id) is not int or project_id <= 0:
            raise ValueError("the project ID isn't valid")

        #finding the selected project
        selected_project = None
        for project in self.projects:
            if project["project_id"] == project_id:
                selected_project = project
                break

        #checking that the projects actually exist
        if selected_project is None:
            raise ValueError("the project doesnt exist")

        #checking that the project is active
        if selected_project["status"] != "Active":
            raise ValueError("there can only be milestones made for active projects")

        #validating the milestone name
        if not isinstance(name, str):
            raise ValueError("the name has to be in a text format")
        name = name.strip()
        if len(name) < 3 or len(name) > 100:
            raise ValueError("the name has to be between 3 to 100 characters")

        #validating the decription
        if not isinstance(description, str):
            raise ValueError("the description has to be in a text format")
        description = description.strip()
        if len(description) == 0 or len(description) > 500:
            raise ValueError("the description has to be between 1 to 500 characters")

        #checking for the same names
        for milestone in self.milestones:
            if milestone["project_id"] == project_id:
                if milestone["name"].casefold() == name.casefold():
                    raise ValueError("this name already exists")

        #validating the target date
        date_format = "%d/%m/%Y"
        try:
            milestone_date = datetime.strptime(target_date, date_format).date()
            if milestone_date.strftime(date_format) != target_date:
                raise ValueError("the date is in a wrong format")
        except (ValueError, TypeError):
            raise ValueError("the date must be in this format: dd/mm/yyyy")

        #getting the dates
        project_start = datetime.strptime(selected_project["start_date"], date_format).date()
        project_end = datetime.strptime(selected_project["end_date"], date_format).date()

        #checking of the date is in the project timeframe
        if milestone_date < project_start:
            raise ValueError("the date is before the start of the project")
        if milestone_date > project_end:
            raise ValueError("the date is after the end of the project")

        #making the milestone ID
        milestone_id = 1
        for milestone in self.milestones:
            if milestone["milestone_id"] >= milestone_id:
                milestone_id = milestone["milestone_id"] + 1

        #making the milestone
        new_milestone = {"milestone_id": milestone_id, "project_id": project_id, "name": name, "description": description, "target_date": target_date, "status": "To Do"}

        #adding the milestone to the list
        self.milestones.append(new_milestone)

        return new_milestone

    #US29: the milestone status management
    def update_milestone_status(self, milestone_id, new_status):
        #validating the ID
        if type(milestone_id) is not int or milestone_id <= 0:
            raise ValueError("this ID isn't valid")

        #validating the new status
        valid_statuses = ["To Do", "In Progress", "Completed"]
        if new_status not in valid_statuses:
            raise ValueError("this status isn't valid")

        #finding the milestone
        selected_milestone = None
        for milestone in self.milestones:
            if milestone["milestone_id"] == milestone_id:
                selected_milestone = milestone
                break

        #checkigng that it exists
        if selected_milestone is None:
            raise ValueError("the milestone doesn't exist")

        #updating the milestone status
        selected_milestone["status"] = new_status

        return selected_milestone