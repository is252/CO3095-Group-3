
import math


class TeamMember:

    def __init__(self, team_members=None, user_loader=None):
        self.team_members = team_members if team_members is not None else []
        self.user_loader = user_loader

    # US05 - Team Member Registration
    def register_team_member(self, username, role, skills, available_hours):

        # Validate username
        if not isinstance(username, str) or not username.strip():
            raise ValueError("Username must be non-empty text.")

        username = username.strip()

        # Checks that the username belongs to a registered user
        if self.user_loader is None:
            raise ValueError("User account storage is not configured.")

        try:
            users = self.user_loader()
        except (OSError, ValueError) as error:
            raise ValueError("Unable to load registered users.") from error

        if not isinstance(users, list):
            raise ValueError("Invalid registered user data.")

        matching_users = []

        for user in users:
            if not isinstance(user, dict):
                raise ValueError("Invalid registered user data.")

            registered_username = user.get("username")

            if not isinstance(registered_username, str) or not registered_username.strip():
                raise ValueError("Invalid registered user data.")

            if registered_username.lower() == username.lower():
                matching_users.append(registered_username)

        if not matching_users:
            raise ValueError("User account does not exist.")

        if len(matching_users) > 1:
            raise ValueError("Duplicate registered user accounts.")

        username = matching_users[0]



        # Check for duplicate members
        for member in self.team_members:
            if member["username"].casefold() == username.casefold():
                raise ValueError("Team member already exists.")

        # Validate role
        if not isinstance(role, str) or not role.strip():
            raise ValueError("Role must be non-empty text.")

        role = role.strip()

        # Validate skills
        if not isinstance(skills, list):
            raise ValueError("Skills must be a list.")

        checked_skills = []

        for skill in skills:
            if not isinstance(skill, str) or not skill.strip():
                raise ValueError("Invalid skill.")

            skill = skill.strip()

            if skill in checked_skills:
                raise ValueError("Duplicate skill.")

            checked_skills.append(skill)

        # Validate availability
        if isinstance(available_hours, bool):
            raise ValueError("Available hours must be numeric.")

        if not isinstance(available_hours, (int, float)):
            raise ValueError("Available hours must be numeric.")

        if isinstance(available_hours, float) and not math.isfinite(available_hours):
            raise ValueError("Available hours must be finite.")

        if available_hours < 0:
            raise ValueError("Available hours cannot be negative.")

        # Generate member ID
        member_id = max(
            (member["member_id"] for member in self.team_members),
            default=0
        ) + 1

        # Create and store team member
        member = {
            "member_id": member_id,
            "username": username,
            "role": role,
            "skills": checked_skills,
            "available": available_hours > 0,
            "available_hours": available_hours,
            "project_ids": []
        }

        self.team_members.append(member)

        return member

    # US06 - Project Team Assignment
    def assign_member_to_project(self, member_id, project_id, projects):

        # Validate member ID
        if type(member_id) is not int or member_id <= 0:
            raise ValueError("Invalid member ID.")

        # Validate project ID
        if type(project_id) is not int or project_id <= 0:
            raise ValueError("Invalid project ID.")

        # Find the team member
        selected_member = None

        for member in self.team_members:
            if member["member_id"] == member_id:
                selected_member = member
                break

        if selected_member is None:
            raise ValueError("Team member does not exist.")

        # Find the project
        selected_project = None

        for project in projects:
            if project["project_id"] == project_id:
                selected_project = project
                break

        if selected_project is None:
            raise ValueError("Project does not exist.")

        # Check project status
        if selected_project["status"] != "Active":
            raise ValueError("Project is not active.")

        # Prevent duplicate assignments
        if project_id in selected_member["project_ids"]:
            raise ValueError(
                "Team member is already assigned to this project."
            )

        # Assign the member to the project
        selected_member["project_ids"].append(project_id)

        return selected_member
