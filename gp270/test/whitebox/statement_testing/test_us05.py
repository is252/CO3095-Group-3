"""US05 statement testing: deliberately execute every normal/error statement."""
import unittest

from source.team_member import TeamMember
from gp270.test.us05_helpers import (
    RegistrationAssertions, account, existing_member, make_manager
)


class TestUS05ST(RegistrationAssertions, unittest.TestCase):
    # ST05-01: execute successful record creation and append.
    def test_st05_01_success(self):
        self.assert_registered(make_manager(), skills=[" Python ", "Git"], hours=1.5)

    # ST05-02: execute username error.
    def test_st05_02_invalid_username(self):
        self.assert_rejected(make_manager(), 'Username must be non-empty text.', username=None)

    # ST05-03: execute missing configuration error.
    def test_st05_03_loader_missing(self):
        self.assert_rejected(TeamMember(), 'User account storage is not configured.')

    # ST05-04: execute exception conversion.
    def test_st05_04_loader_raises(self):
        self.storage_failure(OSError("broken file"))

    # ST05-05: execute invalid collection error.
    def test_st05_05_nonlist_users(self):
        self.assert_rejected(TeamMember(user_loader=lambda: {}), 'Invalid registered user data.')

    # ST05-06: execute non-dictionary record error.
    def test_st05_06_nondict_record(self):
        self.assert_rejected(make_manager(users=[1]), 'Invalid registered user data.')

    # ST05-07: execute invalid stored username error.
    def test_st05_07_missing_record_name(self):
        self.assert_rejected(make_manager(users=[{}]), 'Invalid registered user data.')

    # ST05-08: execute empty-match error.
    def test_st05_08_no_matches(self):
        self.assert_rejected(make_manager(), 'User account does not exist.', username="Nobody")

    # ST05-09: execute duplicate-account error.
    def test_st05_09_multiple_matches(self):
        self.assert_rejected(make_manager(users=[account("Alice"), account("ALICE")]), 'Duplicate registered user accounts.')

    # ST05-10: execute duplicate-member error.
    def test_st05_10_duplicate_member(self):
        self.assert_rejected(make_manager(members=[existing_member(7, "Alice")]), 'Team member already exists.')

    # ST05-11: execute role error.
    def test_st05_11_invalid_role(self):
        self.assert_rejected(make_manager(), 'Role must be non-empty text.', role="")

    # ST05-12: execute invalid container error.
    def test_st05_12_invalid_skills(self):
        self.assert_rejected(make_manager(), 'Skills must be a list.', skills=None)

    # ST05-13: execute invalid skill error.
    def test_st05_13_invalid_skill(self):
        self.assert_rejected(make_manager(), 'Invalid skill.', skills=[None])

    # ST05-14: execute duplicate-skill error.
    def test_st05_14_duplicate_skill(self):
        self.assert_rejected(make_manager(), 'Duplicate skill.', skills=["Git", "Git"])

    # ST05-15: execute Boolean hours guard.
    def test_st05_15_bool_hours(self):
        self.assert_rejected(make_manager(), 'Available hours must be numeric.', hours=False)

    # ST05-16: execute numeric type guard.
    def test_st05_16_wrong_type_hours(self):
        self.assert_rejected(make_manager(), 'Available hours must be numeric.', hours="1")

    # ST05-17: execute nonfinite float guard.
    def test_st05_17_nonfinite(self):
        self.assert_rejected(make_manager(), 'Available hours must be finite.', hours=float("inf"))

    # ST05-18: execute negative hours guard.
    def test_st05_18_negative(self):
        self.assert_rejected(make_manager(), 'Available hours cannot be negative.', hours=-1)

    # ST05-19: execute ID generator for populated shared list.
    def test_st05_19_existing_members(self):
        members = [existing_member(9, "Bob"), existing_member(2, "Chloe")]
        manager = make_manager(members=members)
        self.assert_registered(manager, member_id=10, hours=0)
        self.assertIs(manager.team_members, members)


if __name__ == "__main__":
    unittest.main()
