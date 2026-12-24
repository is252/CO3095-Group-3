
import math


class TeamMember:

    def __init__(self, team_members=None):
        self.team_members = team_members if team_members is not None else []

    # US05 - Team Member Registration
    def register_team_member(self, username, role, skills, available_hours):

        # Validate username
        if not isinstance(username, str) or not username.strip():
            raise ValueError("Username must be non-empty text.")

        username = username.strip()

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
