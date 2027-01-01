"""US05 equivalence partitioning: input and account-state classes."""
import unittest

from source.team_member import TeamMember
from gp270.test.us05_helpers import (
    RegistrationAssertions, account, existing_member, make_manager
)


class TestUS05EP(RegistrationAssertions, unittest.TestCase):
    # EP05-01: registered user with valid role, skills and hours.
    def test_ep05_01_valid(self):
        self.assert_registered(make_manager())

    # EP05-02: unregistered username.
    def test_ep05_02_missing_user(self):
        self.assert_rejected(make_manager(), 'User account does not exist.', username="Nobody")

    # EP05-03: empty username.
    def test_ep05_03_empty_username(self):
        self.assert_rejected(make_manager(), 'Username must be non-empty text.', username="")

    # EP05-04: non-string username.
    def test_ep05_04_nontext_username(self):
        self.assert_rejected(make_manager(), 'Username must be non-empty text.', username=123)

    # EP05-05: whitespace-only username.
    def test_ep05_05_whitespace_username(self):
        self.assert_rejected(make_manager(), 'Username must be non-empty text.', username="   ")

    # EP05-06: case-insensitive account match; retain stored spelling.
    def test_ep05_06_case_insensitive(self):
        self.assert_registered(make_manager(), username="aLICE", canonical="Alice")

    # EP05-07: already registered member (case-insensitive).
    def test_ep05_07_duplicate_member(self):
        self.assert_rejected(make_manager(members=[existing_member(2, "Alice")]), 'Team member already exists.', username="ALICE")

    # EP05-08: non-empty role; surrounding spaces removed.
    def test_ep05_08_valid_role(self):
        self.assert_registered(make_manager(), role=" QA Tester ")

    # EP05-09: empty/whitespace role.
    def test_ep05_09_empty_role(self):
        self.assert_rejected(make_manager(), 'Role must be non-empty text.', role="  ")

    # EP05-10: non-string role.
    def test_ep05_10_nontext_role(self):
        self.assert_rejected(make_manager(), 'Role must be non-empty text.', role=None)

    # EP05-11: no skills is permitted.
    def test_ep05_11_empty_skills(self):
        self.assert_registered(make_manager(), skills=[])

    # EP05-12: multiple distinct non-empty skills, normalized.
    def test_ep05_12_multiple_skills(self):
        self.assert_registered(make_manager(), skills=[" Python ", "Testing"])

    # EP05-13: skills is not a list.
    def test_ep05_13_invalid_skills_container(self):
        self.assert_rejected(make_manager(), 'Skills must be a list.', skills="Python")

    # EP05-14: list contains a blank skill.
    def test_ep05_14_blank_skill(self):
        self.assert_rejected(make_manager(), 'Invalid skill.', skills=["Python", "  "])

    # EP05-15: list contains a non-string skill.
    def test_ep05_15_nontext_skill(self):
        self.assert_rejected(make_manager(), 'Invalid skill.', skills=[42])

    # EP05-16: duplicate normalized skills.
    def test_ep05_16_duplicate_skill(self):
        self.assert_rejected(make_manager(), 'Duplicate skill.', skills=["Python", " Python "])

    # EP05-17: zero availability is valid and unavailable.
    def test_ep05_17_zero_hours(self):
        self.assert_registered(make_manager(), hours=0)

    # EP05-18: positive fractional availability.
    def test_ep05_18_fractional_hours(self):
        self.assert_registered(make_manager(), hours=2.5)

    # EP05-19: negative availability.
    def test_ep05_19_negative_hours(self):
        self.assert_rejected(make_manager(), 'Available hours cannot be negative.', hours=-5)

    # EP05-20: boolean is not a valid hours value.
    def test_ep05_20_boolean_hours(self):
        self.assert_rejected(make_manager(), 'Available hours must be numeric.', hours=True)

    # EP05-21: text is not a valid hours value.
    def test_ep05_21_non_numeric_hours(self):
        self.assert_rejected(make_manager(), 'Available hours must be numeric.', hours="12")

    # EP05-22: NaN and both infinities are invalid.
    def test_ep05_22_nonfinite_hours(self):
        for hours in (float("nan"), float("inf"), float("-inf")):
            with self.subTest(hours=hours):
                self.assert_rejected(make_manager(), 'Available hours must be finite.', hours=hours)

    # EP05-23: no accounts exist.
    def test_ep05_23_no_registered_accounts(self):
        self.assert_rejected(make_manager(users=[]), 'User account does not exist.')

    # EP05-24: account storage integration missing.
    def test_ep05_24_account_loader_unconfigured(self):
        self.assert_rejected(TeamMember(), 'User account storage is not configured.')

    # EP05-25: unreadable account file.
    def test_ep05_25_storage_io_failure(self):
        self.storage_failure(OSError("file unreadable"))

    # EP05-26: malformed account JSON produces ValueError.
    def test_ep05_26_storage_parse_failure(self):
        self.storage_failure(ValueError("invalid JSON"))

    # EP05-27: malformed loaded collection.
    def test_ep05_27_storage_wrong_top_level(self):
        self.assert_rejected(TeamMember(user_loader=lambda: {}), 'Invalid registered user data.')

    # EP05-28: malformed user record.
    def test_ep05_28_storage_nonrecord(self):
        self.assert_rejected(make_manager(users=["Alice"]), 'Invalid registered user data.')

    # EP05-29: malformed user record missing username.
    def test_ep05_29_storage_missing_username(self):
        self.assert_rejected(make_manager(users=[{}]), 'Invalid registered user data.')

    # EP05-30: two accounts match one name.
    def test_ep05_30_storage_ambiguous_username(self):
        self.assert_rejected(make_manager(users=[account("Alice"), account("ALICE")]), 'Duplicate registered user accounts.')

    # EP05-31: load the latest users, do not cache the initial list.
    def test_ep05_31_new_account_visible(self):
        users = []
        manager = make_manager(users=users)
        self.assert_rejected(manager, 'User account does not exist.')
        users.append(account("Alice"))
        self.assert_registered(manager)

    # EP05-32 / regression: US01 permits distinct lower()-normalized accounts Straße and Strasse.
    def test_ep05_32_distinct_unicode_accounts(self):
        manager = make_manager(users=[account("Straße"), account("Strasse")])
        self.assert_registered(manager, username="Straße")
        self.assert_registered(manager, username="Strasse", member_id=2)


if __name__ == "__main__":
    unittest.main()
