import json
import os
from copy import deepcopy
from datetime import datetime
from graphlib import TopologicalSorter, CycleError
from pathlib import Path
from string import hexdigits
from tempfile import NamedTemporaryFile


class DataManager:

    CORE_COLLECTIONS = ("projects", "tasks", "team_members")
    PRIORITIES = ("Low", "Medium", "High")
    TASK_STATUSES = ("To Do", "In Progress", "Completed")

    # US17 - Initialise the save file and its date format
    def __init__(self, filename="project_data.json", date_format="%Y-%m-%d"):
        if date_format not in ("%Y-%m-%d", "%d/%m/%Y"):
            raise ValueError("Unsupported date format.")

        self.filename = Path(filename)
        self.date_format = date_format

    # US17 - Check required fields and their types
    def _validate_fields(self, record, fields, label):
        if not isinstance(record, dict):
            raise ValueError(f"Invalid record in {label}.")

        for field, allowed_types in fields.items():
            if field not in record:
                raise ValueError(f"Missing {field} in {label}.")

            if type(record[field]) not in allowed_types:
                raise ValueError(f"Invalid {field} in {label}.")

    # US17 - Validate and index records by ID
    def _index_records(self, records, id_field, fields, label):
        if not isinstance(records, list):
            raise ValueError(f"{label} must be a list.")

        indexed = {}

        for record in records:
            self._validate_fields(record, fields, label)
            record_id = record[id_field]

            if record_id <= 0:
                raise ValueError(f"Invalid ID in {label}.")

            if record_id in indexed:
                raise ValueError(f"Duplicate ID in {label}.")

            indexed[record_id] = record

        return indexed

    # US17 - Validate lists of referenced IDs
    def _validate_ids(self, ids, records, label):
        seen = set()

        for record_id in ids:
            if type(record_id) is not int or record_id <= 0:
                raise ValueError(f"Invalid ID in {label}.")

            if record_id not in records:
                raise ValueError(f"Unknown ID in {label}.")

            if record_id in seen:
                raise ValueError(f"Duplicate ID in {label}.")

            seen.add(record_id)

    # US17 - Validate text length
    def _validate_text(self, value, label, minimum=1, maximum=None):
        if not isinstance(value, str):
            raise ValueError(f"{label} must be text.")

        length = len(value.strip())

        if length < minimum or (maximum is not None and length > maximum):
            raise ValueError(f"Invalid length for {label}.")

    # US17 - Parse a date without changing its saved representation
    def _parse_date(self, value):
        try:
            parsed = datetime.strptime(value, self.date_format).date()
            if self.date_format == "%Y-%m-%d":
                canonical = parsed.isoformat()
            else:
                canonical = f"{parsed.day:02d}/{parsed.month:02d}/{parsed.year:04d}"

            if canonical != value:
                raise ValueError("Date is not in the expected format.")

        except (ValueError, TypeError) as error:
            raise ValueError(f"Invalid date: expected {self.date_format}.") from error

        return parsed

    # US17 - Reject known plaintext password fields anywhere in the data
    def _check_password_fields(self, data):
        blocked = {"password", "confirm_password", "password_confirmation",
                   "plaintext_password", "plain_password", "raw_password"}
        pending = [data]

        while pending:
            current = pending.pop()

            if isinstance(current, dict):
                for key, value in current.items():
                    if key.casefold() in blocked:
                        raise ValueError("Plaintext password fields must not be saved.")
                    pending.append(value)

            elif isinstance(current, list):
                pending.extend(current)

    # US17 - Validate existing registered user records
    def _validate_users(self, users):
        if not isinstance(users, list):
            raise ValueError("Users must be a list.")

        usernames = set()
        emails = set()

        for user in users:
            self._validate_fields(user, {
                "username": (str,),
                "email": (str,),
                "salt": (str,),
                "password_hash": (str,)
            }, "users")

            username = user["username"]
            email = user["email"]

            if len(username) < 3 or not username.isalnum():
                raise ValueError("Invalid registered username.")

            if not email.strip() or "@" not in email or "." not in email.split("@")[-1]:
                raise ValueError("Invalid registered email.")

            if username.lower() in usernames or email.lower() in emails:
                raise ValueError("Duplicate registered username or email.")

            if len(user["salt"]) != 32 or any(c not in hexdigits for c in user["salt"]):
                raise ValueError("Invalid password salt.")

            if (len(user["password_hash"]) != 64
                    or any(c not in hexdigits for c in user["password_hash"])):
                raise ValueError("Invalid password hash.")

            usernames.add(username.lower())
            emails.add(email.lower())

    # US17 - Validate optional backlog and acceptance criteria
    def _validate_backlog(self, data):
        if "backlog" in data:
            backlog = self._index_records(data["backlog"], "id", {
                "id": (int,),
                "type": (str,),
                "title": (str,),
                "description": (str,)
            }, "backlog")

            for item in backlog.values():
                if item["type"] not in ("Feature Request", "Bug"):
                    raise ValueError("Invalid backlog item type.")

                self._validate_text(item["title"], "backlog title")
                self._validate_text(item["description"], "backlog description")

                if "priority" in item:
                    if type(item["priority"]) is not int or item["priority"] not in (1, 2, 3):
                        raise ValueError("Invalid backlog priority.")

        if "acceptance_criteria" in data:
            criteria = data["acceptance_criteria"]

            if not isinstance(criteria, dict):
                raise ValueError("Acceptance criteria must be a dictionary.")

            for story_id, statements in criteria.items():
                self._validate_text(story_id, "user story ID")

                if not isinstance(statements, list):
                    raise ValueError("Acceptance criteria must be lists.")

                for statement in statements:
                    self._validate_text(statement, "acceptance criterion")

    # US17 - Validate optional subtasks
    def _validate_subtasks(self, task):
        subtasks = self._index_records(task["subtasks"], "subtask_id", {
            "subtask_id": (int,),
            "parent_task_id": (int,),
            "name": (str,),
            "description": (str,),
            "status": (str,)
        }, "subtasks")

        for subtask in subtasks.values():
            if subtask["parent_task_id"] != task["task_id"]:
                raise ValueError("Invalid subtask parent.")

            self._validate_text(subtask["name"], "subtask name", 3, 100)

            if subtask["status"] not in self.TASK_STATUSES:
                raise ValueError("Invalid subtask status.")

    # US17 - Validate optional project milestones
    def _validate_milestones(self, milestones, project_periods):
        records = self._index_records(milestones, "milestone_id", {
            "milestone_id": (int,),
            "project_id": (int,),
            "name": (str,),
            "description": (str,),
            "target_date": (str,),
            "status": (str,)
        }, "milestones")

        names = set()

        for item in records.values():
            project_id = item["project_id"]
            if project_id not in project_periods:
                raise ValueError("Milestone references an unknown project.")

            self._validate_text(item["name"], "milestone name", 3, 100)
            self._validate_text(item["description"], "milestone description", 1, 500)

            name_key = (project_id, item["name"].strip().casefold())
            if name_key in names:
                raise ValueError("Duplicate milestone name.")
            names.add(name_key)

            start, end = project_periods[project_id]
            if not start <= self._parse_date(item["target_date"]) <= end:
                raise ValueError("Milestone target date is outside the project.")

            if item["status"] not in self.TASK_STATUSES:
                raise ValueError("Invalid milestone status.")

    # US17 - Validate project records and their date ranges
    def _validate_projects(self, projects):
        periods = {}
        names = set()

        for project_id, project in projects.items():
            name = project["name"].strip()
            self._validate_text(name, "project name", 3, 100)

            if not name[0].isalnum():
                raise ValueError("Project name must begin with a letter or number.")

            if name.casefold() in names:
                raise ValueError("Duplicate project name.")
            names.add(name.casefold())

            if not 0 <= project["budget"] <= 1000000:
                raise ValueError("Project budget must be between 0 and 1000000.")

            if project["priority"] not in self.PRIORITIES:
                raise ValueError("Invalid project priority.")

            if project["status"] not in ("Active", "Archived"):
                raise ValueError("Invalid project status.")

            start = self._parse_date(project["start_date"])
            end = self._parse_date(project["end_date"])

            if end < start:
                raise ValueError("Project end date precedes its start date.")

            periods[project_id] = (start, end)

        return periods

    # US17 - Validate team members and their project references
    def _validate_members(self, members, projects):
        usernames = set()

        for member in members.values():
            self._validate_text(member["username"], "member username")
            self._validate_text(member["role"], "member role")

            username = member["username"].strip().lower()
            if username in usernames:
                raise ValueError("Duplicate team member username.")
            usernames.add(username)

            if member["available_hours"] < 0:
                raise ValueError("Available hours cannot be negative.")

            if member["available"] != (member["available_hours"] > 0):
                raise ValueError("Inconsistent member availability.")

            skills = set()

            for skill in member["skills"]:
                self._validate_text(skill, "team member skill")
                if skill.strip() in skills:
                    raise ValueError("Duplicate team member skill.")
                skills.add(skill.strip())

            self._validate_ids(member["project_ids"], projects,
                               "member project IDs")

    # US17 - Validate task records and the complete dependency graph
    def _validate_tasks(self, tasks, projects, members, project_periods):
        graph = {}
        names = set()

        for task_id, task in tasks.items():
            project_id = task["project_id"]

            if project_id not in projects:
                raise ValueError("Task references an unknown project.")

            self._validate_text(task["name"], "task name", 3, 100)
            self._validate_text(task["description"], "task description", 1, 500)

            name_key = (project_id, task["name"].strip().casefold())
            if name_key in names:
                raise ValueError("Duplicate task name within the project.")
            names.add(name_key)

            if task["priority"] not in self.PRIORITIES:
                raise ValueError("Invalid task priority.")

            if task["status"] not in self.TASK_STATUSES:
                raise ValueError("Invalid task status.")

            if projects[project_id]["status"] == "Archived" and task["status"] != "Completed":
                raise ValueError("Archived project contains an unfinished task.")

            if not 0 < task["estimated_hours"] <= 1000:
                raise ValueError("Task hours must be greater than 0 and at most 1000.")

            start, end = project_periods[project_id]
            if not start <= self._parse_date(task["deadline"]) <= end:
                raise ValueError("Task deadline is outside the project.")

            for skill in task["required_skills"]:
                self._validate_text(skill, "required skill")

            member_id = task["assigned_member"]

            if member_id is not None:
                if member_id not in members:
                    raise ValueError("Task references an unknown team member.")

                if project_id not in members[member_id]["project_ids"]:
                    raise ValueError("Assigned member does not belong to the project.")

            elif task["status"] == "Completed":
                raise ValueError("Completed task has no assigned member.")

            self._validate_ids(task["dependencies"], tasks, "task dependencies")

            for dependency_id in task["dependencies"]:
                if tasks[dependency_id]["project_id"] != project_id:
                    raise ValueError("Cross-project dependency detected.")

                if (task["status"] != "To Do"
                        and tasks[dependency_id]["status"] != "Completed"):
                    raise ValueError("Started task has an unfinished dependency.")

            graph[task_id] = task["dependencies"]

            if "subtasks" in task:
                self._validate_subtasks(task)

        try:
            TopologicalSorter(graph).prepare()
        except CycleError as error:
            raise ValueError("Circular task dependency detected.") from error

    # US17 - Validate the complete saved data structure
    def validate_data(self, data):
        if not isinstance(data, dict):
            raise ValueError("Project data must be a dictionary.")

        # Reject non-finite numbers, unsupported values and lossy conversions
        try:
            encoded = json.dumps(data, allow_nan=False)
            if json.loads(encoded) != data:
                raise ValueError("JSON conversion changes the data.")
        except (TypeError, ValueError, RecursionError) as error:
            raise ValueError("Data must contain valid JSON values.") from error

        self._check_password_fields(data)

        projects = self._index_records(data.get("projects"), "project_id", {
            "project_id": (int,), "name": (str,), "budget": (int, float),
            "start_date": (str,), "end_date": (str,),
            "priority": (str,), "status": (str,)
        }, "projects")

        tasks = self._index_records(data.get("tasks"), "task_id", {
            "task_id": (int,), "project_id": (int,), "name": (str,),
            "description": (str,), "priority": (str,), "deadline": (str,),
            "estimated_hours": (int, float), "required_skills": (list,),
            "dependencies": (list,), "status": (str,),
            "assigned_member": (int, type(None))
        }, "tasks")

        members = self._index_records(data.get("team_members"), "member_id", {
            "member_id": (int,), "username": (str,), "role": (str,),
            "skills": (list,), "available": (bool,),
            "available_hours": (int, float), "project_ids": (list,)
        }, "team_members")

        project_periods = self._validate_projects(projects)
        self._validate_members(members, projects)
        self._validate_tasks(tasks, projects, members, project_periods)

        if "users" in data:
            self._validate_users(data["users"])

            registered_usernames = {
                user["username"].lower()
                for user in data["users"]
            }

            for member in members.values():
                if member["username"].strip().lower() not in registered_usernames:
                    raise ValueError("Team member references an unknown user account.")

        if "milestones" in data:
            self._validate_milestones(data["milestones"], project_periods)

        self._validate_backlog(data)

        for collection in ("bookmarks", "history"):
            if collection in data and not isinstance(data[collection], list):
                raise ValueError(f"{collection} must be a list.")

        return True

    # US17 - Collect an independent snapshot of the application's collections
    def collect_data(self, collections):
        self.validate_data(collections)
        return deepcopy(collections)

    # US17 - Restore validated data into existing shared lists or dictionaries
    def restore_data(self, data, collections):
        snapshot = self.collect_data(data)

        if not isinstance(collections, dict):
            raise ValueError("Restore targets must be a dictionary.")

        for name in self.CORE_COLLECTIONS:
            if name not in collections:
                raise ValueError(f"Missing restore target: {name}.")

        # Validate every target before modifying any of them
        seen = set()

        for name, target in collections.items():
            if name not in snapshot:
                raise ValueError(f"Missing saved collection: {name}.")

            if type(target) not in (list, dict) or type(target) is not type(snapshot[name]):
                raise ValueError(f"Invalid restore target for {name}.")

            if id(target) in seen:
                raise ValueError("Different collections cannot share a restore target.")
            seen.add(id(target))

        # Update in place so other managers keep their references
        for name, target in collections.items():
            if isinstance(target, list):
                target[:] = snapshot[name]
            else:
                target.clear()
                target.update(snapshot[name])

    # US17 - Reject duplicate keys when reading JSON
    def _unique_object(self, pairs):
        result = {}

        for key, value in pairs:
            if key in result:
                raise ValueError(f"Duplicate JSON key: {key}")

            result[key] = value

        return result

    # US17 - Save validated data safely
    def save_data(self, data):
        snapshot = self.collect_data(data)
        temporary_path = None

        try:
            with NamedTemporaryFile(
                    mode="w", encoding="utf-8",
                    dir=self.filename.parent,
                    prefix=self.filename.name + ".",
                    suffix=".tmp", delete=False) as file:

                temporary_path = Path(file.name)
                json.dump(snapshot, file, indent=4, allow_nan=False)
                file.flush()
                os.fsync(file.fileno())

            os.replace(temporary_path, self.filename)

        finally:
            if temporary_path is not None:
                temporary_path.unlink(missing_ok=True)

    # US17 - Load and validate existing data
    def load_data(self):
        try:
            with self.filename.open("r", encoding="utf-8") as file:
                data = json.load(file, object_pairs_hook=self._unique_object)

        except (ValueError, RecursionError) as error:
            raise ValueError("Invalid or corrupted JSON file.") from error

        self.validate_data(data)

        return data
