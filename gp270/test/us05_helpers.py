"""Independent fixtures and reusable assertions for US05 tests."""
from copy import deepcopy
import re

from source.team_member import TeamMember


def account(username):
    # Only username is consumed by US05. no real account/password data.
    return {"username": username}


def make_manager(users=None, members=None):
    if users is None:
        users = [account("Alice"), account("Bob"), account("Chloe")]
    return TeamMember(team_members=members, user_loader=lambda: users)


def existing_member(member_id, username):
    return {
        "member_id": member_id, "username": username, "role": "Developer",
        "skills": ["Python"], "available": True, "available_hours": 12,
        "project_ids": []
    }


class RegistrationAssertions:
    """Shared oracle: test the complete output and check no mutation on rejection."""

    def assert_registered(self, manager, username="Alice", role="Developer",
                          skills=None, hours=12, canonical=None, member_id=1):
        if skills is None:
            skills = ["Python"]
        expected = {
            "member_id": member_id,
            "username": canonical if canonical is not None else username.strip(),
            "role": role.strip(),
            "skills": [skill.strip() for skill in skills],
            "available": hours > 0,
            "available_hours": hours,
            "project_ids": []
        }
        before = deepcopy(manager.team_members)
        skills_before = deepcopy(skills)
        result = manager.register_team_member(username, role, skills, hours)
        self.assertEqual(result, expected)
        self.assertEqual(manager.team_members, before + [expected])
        self.assertIs(manager.team_members[-1], result)
        self.assertEqual(skills, skills_before)
        return result

    def assert_rejected(self, manager, message, username="Alice",
                        role="Developer", skills=("DEFAULT",), hours=12):
        if skills == ("DEFAULT",):
            skills = ["Python"]
        before = deepcopy(manager.team_members)
        with self.assertRaisesRegex(ValueError, "^" + re.escape(message) + "$"):
            manager.register_team_member(username, role, skills, hours)
        self.assertEqual(manager.team_members, before)

    def storage_failure(self, error):
        def broken_loader():
            raise error
        manager = TeamMember(user_loader=broken_loader)
        self.assert_rejected(manager, "Unable to load registered users.")
