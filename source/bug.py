
import json
import os


BUG_FILE = "bugs.json"


class Bug:

    # US20 - Valid bug severity levels
    SEVERITY_LEVELS = ["Critical", "High", "Medium", "Low"]

    # US19 - Initialise bug storage
    def __init__(self):
        self.bugs = self.load_bugs()

    # US19 - Load existing reported bugs
    def load_bugs(self):
        if not os.path.exists(BUG_FILE):
            return []

        try:
            with open(BUG_FILE, "r", encoding="utf-8") as file:
                bugs = json.load(file)

            if not isinstance(bugs, list):
                raise ValueError("Invalid bug data.")

            return bugs

        except (json.JSONDecodeError, OSError):
            raise ValueError("Unable to load bug records.")

    # US19 - Save reported bugs
    def save_bugs(self):
        with open(BUG_FILE, "w", encoding="utf-8") as file:
            json.dump(self.bugs, file, indent=4)

    # US19 - Report a new bug
    def report_bug(self, title, description, project_id):

        if not isinstance(title, str) or not title.strip():
            raise ValueError("Bug title cannot be empty.")

        if not isinstance(description, str) or not description.strip():
            raise ValueError("Bug description cannot be empty.")

        if type(project_id) is not int or project_id <= 0:
            raise ValueError("Invalid project ID.")

        bug_id = max(
            (bug["bug_id"] for bug in self.bugs),
            default=0
        ) + 1

        new_bug = {
            "bug_id": bug_id,
            "title": title.strip(),
            "description": description.strip(),
            "project_id": project_id
        }

        self.bugs.append(new_bug)
        self.save_bugs()

        return new_bug

    # US19 - Retrieve a reported bug
    def get_bug(self, bug_id):

        if type(bug_id) is not int or bug_id <= 0:
            raise ValueError("Invalid bug ID.")

        for bug in self.bugs:
            if bug["bug_id"] == bug_id:
                return bug

        raise ValueError("Bug not found.")

    # US19 - Retrieve all reported bugs
    def get_all_bugs(self):
        return self.bugs.copy()

    # US20 - Assign or update bug severity
    def set_severity(self, bug_id, severity):

        if type(bug_id) is not int or bug_id <= 0:
            raise ValueError("Invalid bug ID.")

        if not isinstance(severity, str):
            raise ValueError("Invalid severity level.")

        severity = severity.strip().capitalize()

        if severity not in self.SEVERITY_LEVELS:
            raise ValueError(
                "Severity must be Critical, High, Medium or Low."
            )

        bug = self.get_bug(bug_id)

        bug["severity"] = severity

        self.save_bugs()

        return bug