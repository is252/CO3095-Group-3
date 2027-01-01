"""US05 decision/branch testing: each guard outcome, loop enters/exits, exception path."""
import unittest

from source.team_member import TeamMember
from gp270.test.us05_helpers import (
    RegistrationAssertions, account, existing_member, make_manager
)


class TestUS05BT(RegistrationAssertions, unittest.TestCase):
    # BT05-01: successful path; empty member list, integer hours, zero skills.
    def test_bt05_01_normal_empty_members(self):
        self.assert_registered(make_manager(), skills=[], hours=0)

    # BT05-02: success through non-matching account and member, generator iterates.
    def test_bt05_02_normal_populated_members(self):
        self.assert_registered(make_manager(users=[account("Bob"),account("Alice")], members=[existing_member(8,"Bob")]), skills=["Python","Git"], hours=1.5, member_id=9)

    # BT05-03: guard/exception outcome; execute username error.
    def test_bt05_03_guard(self):
        self.assert_rejected(make_manager(), 'Username must be non-empty text.', username=None)

    # BT05-04: guard/exception outcome; execute missing configuration error.
    def test_bt05_04_guard(self):
        self.assert_rejected(TeamMember(), 'User account storage is not configured.')

    # BT05-05: guard/exception outcome; execute exception conversion.
    def test_bt05_05_guard(self):
        self.storage_failure(OSError("broken file"))

    # BT05-06: guard/exception outcome; execute invalid collection error.
    def test_bt05_06_guard(self):
        self.assert_rejected(TeamMember(user_loader=lambda: {}), 'Invalid registered user data.')

    # BT05-07: guard/exception outcome; execute non-dictionary record error.
    def test_bt05_07_guard(self):
        self.assert_rejected(make_manager(users=[1]), 'Invalid registered user data.')

    # BT05-08: guard/exception outcome; execute invalid stored username error.
    def test_bt05_08_guard(self):
        self.assert_rejected(make_manager(users=[{}]), 'Invalid registered user data.')

    # BT05-09: guard/exception outcome; execute empty-match error.
    def test_bt05_09_guard(self):
        self.assert_rejected(make_manager(), 'User account does not exist.', username="Nobody")

    # BT05-10: guard/exception outcome; execute duplicate-account error.
    def test_bt05_10_guard(self):
        self.assert_rejected(make_manager(users=[account("Alice"), account("ALICE")]), 'Duplicate registered user accounts.')

    # BT05-11: guard/exception outcome; execute duplicate-member error.
    def test_bt05_11_guard(self):
        self.assert_rejected(make_manager(members=[existing_member(7, "Alice")]), 'Team member already exists.')

    # BT05-12: guard/exception outcome; execute role error.
    def test_bt05_12_guard(self):
        self.assert_rejected(make_manager(), 'Role must be non-empty text.', role="")

    # BT05-13: guard/exception outcome; execute invalid container error.
    def test_bt05_13_guard(self):
        self.assert_rejected(make_manager(), 'Skills must be a list.', skills=None)

    # BT05-14: guard/exception outcome; execute invalid skill error.
    def test_bt05_14_guard(self):
        self.assert_rejected(make_manager(), 'Invalid skill.', skills=[None])

    # BT05-15: guard/exception outcome; execute duplicate-skill error.
    def test_bt05_15_guard(self):
        self.assert_rejected(make_manager(), 'Duplicate skill.', skills=["Git", "Git"])

    # BT05-16: guard/exception outcome; execute Boolean hours guard.
    def test_bt05_16_guard(self):
        self.assert_rejected(make_manager(), 'Available hours must be numeric.', hours=False)

    # BT05-17: guard/exception outcome; execute numeric type guard.
    def test_bt05_17_guard(self):
        self.assert_rejected(make_manager(), 'Available hours must be numeric.', hours="1")

    # BT05-18: guard/exception outcome; execute nonfinite float guard.
    def test_bt05_18_guard(self):
        self.assert_rejected(make_manager(), 'Available hours must be finite.', hours=float("inf"))

    # BT05-19: guard/exception outcome; execute negative hours guard.
    def test_bt05_19_guard(self):
        self.assert_rejected(make_manager(), 'Available hours cannot be negative.', hours=-1)

    # BT05-20: user-loop false outcome with empty collection.
    def test_bt05_20_zero_user_iterations(self):
        self.assert_rejected(make_manager(users=[]), 'User account does not exist.')


if __name__ == "__main__":
    unittest.main()
