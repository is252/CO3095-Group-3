"""US05 condition testing: exercise atomic predicates on true/false outcomes where reachable, including short-circuit paths. Coverage.py branch metric is not an independent condition metric."""
import unittest

from source.team_member import TeamMember
from gp270.test.us05_helpers import (
    RegistrationAssertions, account, existing_member, make_manager
)


class TestUS05CT(RegistrationAssertions, unittest.TestCase):
    # CT05-01: valid strings: type check false, blank check false; finite float and positive hours.
    def test_ct05_01_normal(self):
        self.assert_registered(make_manager(), hours=1.5)

    # CT05-02: username not str true; blank operand short-circuited.
    def test_ct05_02_username_type(self):
        self.assert_rejected(make_manager(), 'Username must be non-empty text.', username=1)

    # CT05-03: username type false, blank operand true.
    def test_ct05_03_username_blank(self):
        self.assert_rejected(make_manager(), 'Username must be non-empty text.', username=" ")

    # CT05-04: loader is None true.
    def test_ct05_04_storage_loader_none(self):
        self.assert_rejected(TeamMember(), 'User account storage is not configured.')

    # CT05-05: loaded value is not list true.
    def test_ct05_05_storage_list_false(self):
        self.assert_rejected(TeamMember(user_loader=lambda: 0), 'Invalid registered user data.')

    # CT05-06: record not dict true.
    def test_ct05_06_record_not_dict(self):
        self.assert_rejected(make_manager(users=[1]), 'Invalid registered user data.')

    # CT05-07: stored username not str true; blank short-circuited.
    def test_ct05_07_stored_username_type(self):
        self.assert_rejected(make_manager(users=[account(None)]), 'Invalid registered user data.')

    # CT05-08: stored username type false, blank operand true.
    def test_ct05_08_stored_username_blank(self):
        self.assert_rejected(make_manager(users=[account(" ")]), 'Invalid registered user data.')

    # CT05-09: name equality false; no matches true.
    def test_ct05_09_matching_false(self):
        self.assert_rejected(make_manager(users=[account("Bob")]), 'User account does not exist.')

    # CT05-10: name equality true twice; matches>1 true.
    def test_ct05_10_matching_multiple(self):
        self.assert_rejected(make_manager(users=[account("Alice"),account("ALICE")]), 'Duplicate registered user accounts.')

    # CT05-11: duplicate comparison true.
    def test_ct05_11_member_duplicate(self):
        self.assert_rejected(make_manager(members=[existing_member(7,"Alice")]), 'Team member already exists.')

    # CT05-12: duplicate comparison false; nonempty list used.
    def test_ct05_12_member_distinct(self):
        self.assert_registered(make_manager(members=[existing_member(7,"Bob")]), member_id=8)

    # CT05-13: role not str true, blank short-circuited.
    def test_ct05_13_role_type(self):
        self.assert_rejected(make_manager(), 'Role must be non-empty text.', role=1)

    # CT05-14: role type false, blank true.
    def test_ct05_14_role_blank(self):
        self.assert_rejected(make_manager(), 'Role must be non-empty text.', role=" ")

    # CT05-15: not list true.
    def test_ct05_15_skills_type(self):
        self.assert_rejected(make_manager(), 'Skills must be a list.', skills="Git")

    # CT05-16: skill not str true, blank short-circuited.
    def test_ct05_16_skill_type(self):
        self.assert_rejected(make_manager(), 'Invalid skill.', skills=[1])

    # CT05-17: skill type false, blank true.
    def test_ct05_17_skill_blank(self):
        self.assert_rejected(make_manager(), 'Invalid skill.', skills=[" "])

    # CT05-18: skill membership true on later iteration.
    def test_ct05_18_skill_duplicate(self):
        self.assert_rejected(make_manager(), 'Duplicate skill.', skills=["Git", "Git"])

    # CT05-19: bool true, subsequent numeric guards not reached.
    def test_ct05_19_hours_bool(self):
        self.assert_rejected(make_manager(), 'Available hours must be numeric.', hours=True)

    # CT05-20: bool false, not numeric true.
    def test_ct05_20_hours_wrong_type(self):
        self.assert_rejected(make_manager(), 'Available hours must be numeric.', hours="1")

    # CT05-21: is float false, isfinite short-circuited; available false.
    def test_ct05_21_hours_int(self):
        self.assert_registered(make_manager(), hours=0)

    # CT05-22: is float true AND not isfinite true.
    def test_ct05_22_hours_float_nonfinite(self):
        self.assert_rejected(make_manager(), 'Available hours must be finite.', hours=float("nan"))

    # CT05-23: finite float true but negative comparison true.
    def test_ct05_23_hours_negative(self):
        self.assert_rejected(make_manager(), 'Available hours cannot be negative.', hours=-0.5)

    # CT05-24: exceptional path when parsing fails.
    def test_ct05_24_loader_valueerror(self):
        self.storage_failure(ValueError("invalid JSON"))


if __name__ == "__main__":
    unittest.main()
