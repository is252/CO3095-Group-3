"""US05 loop testing: zero, one, two, multiple iterations and early/late exits of three loops and ID generator."""
import unittest

from source.team_member import TeamMember
from gp270.test.us05_helpers import (
    RegistrationAssertions, account, existing_member, make_manager
)


class TestUS05LT(RegistrationAssertions, unittest.TestCase):
    # LT05-01: zero iterations of registered users loop.
    def test_lt05_01_user_loop_zero(self):
        self.assert_rejected(make_manager(users=[]), 'User account does not exist.')

    # LT05-02: one valid user iteration.
    def test_lt05_02_user_loop_one(self):
        self.assert_registered(make_manager(users=[account("Alice")]))

    # LT05-03: two valid users; match last.
    def test_lt05_03_user_loop_two(self):
        self.assert_registered(make_manager(users=[account("Bob"),account("Alice")]))

    # LT05-04: five user iterations; match first does not stop validation.
    def test_lt05_04_user_loop_many(self):
        self.assert_registered(make_manager(users=[account(x) for x in ("Alice","Bob","Chloe","Dan","Eve")]))

    # LT05-05: terminate user loop on invalid first record.
    def test_lt05_05_user_invalid_first(self):
        self.assert_rejected(make_manager(users=[{},account("Alice")]), 'Invalid registered user data.')

    # LT05-06: terminate user loop on malformed last record after match.
    def test_lt05_06_user_invalid_last(self):
        self.assert_rejected(make_manager(users=[account("Alice"),account("Bob"),{}]), 'Invalid registered user data.')

    # LT05-07: zero existing members; generator default 0.
    def test_lt05_07_member_loop_zero(self):
        self.assert_registered(make_manager())

    # LT05-08: one existing member; generator scans one ID.
    def test_lt05_08_member_loop_one(self):
        self.assert_registered(make_manager(members=[existing_member(5,"Bob")]), member_id=6)

    # LT05-09: two existing members with unordered IDs.
    def test_lt05_09_member_loop_two(self):
        self.assert_registered(make_manager(members=[existing_member(9,"Bob"),existing_member(2,"Chloe")]), member_id=10)

    # LT05-10: five existing members; ID from maximum, not list length.
    def test_lt05_10_member_loop_many(self):
        self.assert_registered(make_manager(members=[existing_member(i,n) for i,n in [(3,"Bob"),(20,"Chloe"),(1,"Dan"),(6,"Eve"),(2,"Frank")]]), member_id=21)

    # LT05-11: terminate duplicate search in first iteration.
    def test_lt05_11_duplicate_member_first(self):
        self.assert_rejected(make_manager(members=[existing_member(1,"Alice"),existing_member(2,"Bob")]), 'Team member already exists.')

    # LT05-12: terminate duplicate search in final iteration.
    def test_lt05_12_duplicate_member_last(self):
        self.assert_rejected(make_manager(members=[existing_member(2,"Bob"),existing_member(1,"Alice")]), 'Team member already exists.')

    # LT05-13: zero skills.
    def test_lt05_13_skills_loop_zero(self):
        self.assert_registered(make_manager(), skills=[])

    # LT05-14: one skill.
    def test_lt05_14_skills_loop_one(self):
        self.assert_registered(make_manager(), skills=["Git"])

    # LT05-15: two unique skills.
    def test_lt05_15_skills_loop_two(self):
        self.assert_registered(make_manager(), skills=["Git","SQL"])

    # LT05-16: five unique skills.
    def test_lt05_16_skills_loop_many(self):
        self.assert_registered(make_manager(), skills=["Git","SQL","Go","Python","Testing"])

    # LT05-17: early invalid skill.
    def test_lt05_17_invalid_skill_first(self):
        self.assert_rejected(make_manager(), 'Invalid skill.', skills=["", "Git"])

    # LT05-18: late invalid skill.
    def test_lt05_18_invalid_skill_last(self):
        self.assert_rejected(make_manager(), 'Invalid skill.', skills=["Git", "SQL", ""])

    # LT05-19: late duplicate normalized skill.
    def test_lt05_19_duplicate_skill_last(self):
        self.assert_rejected(make_manager(), 'Duplicate skill.', skills=["Git", "SQL", " Git "])


if __name__ == "__main__":
    unittest.main()
