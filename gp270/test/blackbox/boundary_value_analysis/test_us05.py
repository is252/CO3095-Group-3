"""US05 boundary value analysis: supported string/list sizes and availability boundary."""
import unittest

from source.team_member import TeamMember
from gp270.test.us05_helpers import (
    RegistrationAssertions, account, existing_member, make_manager
)


class TestUS05BVA(RegistrationAssertions, unittest.TestCase):
    # BVA05-01: username length 0.
    def test_bva05_01_username_zero_length(self):
        self.assert_rejected(make_manager(), 'Username must be non-empty text.', username="")

    # BVA05-02: 3-character registered name (US01 minimum); valid fixture.
    def test_bva05_02_username_first_registered_length(self):
        self.assert_registered(make_manager(users=[account("Ann")]), username="Ann")

    # BVA05-03: length 2 cannot match a valid US01 account.
    def test_bva05_03_username_below_us01_min(self):
        self.assert_rejected(make_manager(), 'User account does not exist.', username="An")

    # BVA05-04: length 4 registered name.
    def test_bva05_04_username_above_us01_min(self):
        self.assert_registered(make_manager(users=[account("Anne")]), username="Anne")

    # BVA05-05: role length 0.
    def test_bva05_05_role_zero_length(self):
        self.assert_rejected(make_manager(), 'Role must be non-empty text.', role="")

    # BVA05-06: role length 1.
    def test_bva05_06_role_min_length(self):
        self.assert_registered(make_manager(), role="R")

    # BVA05-07: role length 2.
    def test_bva05_07_role_above_min(self):
        self.assert_registered(make_manager(), role="QA")

    # BVA05-08: minimum skill-list size 0.
    def test_bva05_08_skills_zero(self):
        self.assert_registered(make_manager(), skills=[])

    # BVA05-09: one skill.
    def test_bva05_09_skills_one(self):
        self.assert_registered(make_manager(), skills=["Python"])

    # BVA05-10: two skills.
    def test_bva05_10_skills_two(self):
        self.assert_registered(make_manager(), skills=["Python", "Git"])

    # BVA05-11: skill length 0.
    def test_bva05_11_skill_zero_length(self):
        self.assert_rejected(make_manager(), 'Invalid skill.', skills=[""])

    # BVA05-12: skill length 1.
    def test_bva05_12_skill_min_length(self):
        self.assert_registered(make_manager(), skills=["R"])

    # BVA05-13: skill length 2.
    def test_bva05_13_skill_above_min(self):
        self.assert_registered(make_manager(), skills=["Go"])

    # BVA05-14: just below minimum (0.01 hour step).
    def test_bva05_14_hours_below_zero(self):
        self.assert_rejected(make_manager(), 'Available hours cannot be negative.', hours=-0.01)

    # BVA05-15: minimum hours 0.
    def test_bva05_15_hours_at_zero(self):
        self.assert_registered(make_manager(), hours=0)

    # BVA05-16: just above minimum.
    def test_bva05_16_hours_above_zero(self):
        self.assert_registered(make_manager(), hours=0.01)

    # BVA05-17: integer -1.
    def test_bva05_17_hours_integer_below(self):
        self.assert_rejected(make_manager(), 'Available hours cannot be negative.', hours=-1)

    # BVA05-18: integer 1.
    def test_bva05_18_hours_integer_above(self):
        self.assert_registered(make_manager(), hours=1)

    # BVA05-19: large finite valid value; no specified upper bound.
    def test_bva05_19_large_finite_hours(self):
        self.assert_registered(make_manager(), hours=1e100)

    # BVA05-20: first member ID, empty member collection.
    def test_bva05_20_existing_members_zero(self):
        self.assert_registered(make_manager())

    # BVA05-21: one existing member; ID is max+1.
    def test_bva05_21_existing_members_one(self):
        self.assert_registered(make_manager(members=[existing_member(7, "Bob")]), member_id=8)


if __name__ == "__main__":
    unittest.main()
