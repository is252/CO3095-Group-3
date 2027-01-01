"""US05 category partition: one test per error choice and valid Cartesian combination of specification. IDs map to choices, not unverified generator numbering."""
import unittest

from source.team_member import TeamMember
from gp270.test.us05_helpers import (
    RegistrationAssertions, account, existing_member, make_manager
)


class TestUS05CP(RegistrationAssertions, unittest.TestCase):
    # CP05-E01: isolated [error] choice, Account storage / No matching account.
    def test_cp05_error_01(self):
        self.assert_rejected(make_manager(), 'User account does not exist.', username="Nobody")

    # CP05-E02: isolated [error] choice, Account storage / Not configured.
    def test_cp05_error_02(self):
        self.assert_rejected(TeamMember(), 'User account storage is not configured.')

    # CP05-E03: isolated [error] choice, Account storage / Unreadable storage.
    def test_cp05_error_03(self):
        self.storage_failure(OSError("file unreadable"))

    # CP05-E04: isolated [error] choice, Account storage / Malformed collection.
    def test_cp05_error_04(self):
        self.assert_rejected(TeamMember(user_loader=lambda: {}), 'Invalid registered user data.')

    # CP05-E05: isolated [error] choice, Account storage / Malformed record.
    def test_cp05_error_05(self):
        self.assert_rejected(make_manager(users=[{}]), 'Invalid registered user data.')

    # CP05-E06: isolated [error] choice, Account storage / Duplicate matching accounts.
    def test_cp05_error_06(self):
        self.assert_rejected(make_manager(users=[account("Alice"), account("ALICE")]), 'Duplicate registered user accounts.')

    # CP05-E07: isolated [error] choice, Username / Blank username.
    def test_cp05_error_07(self):
        self.assert_rejected(make_manager(), 'Username must be non-empty text.', username="")

    # CP05-E08: isolated [error] choice, Username / Non-text username.
    def test_cp05_error_08(self):
        self.assert_rejected(make_manager(), 'Username must be non-empty text.', username=123)

    # CP05-E09: isolated [error] choice, Username / Existing team member.
    def test_cp05_error_09(self):
        self.assert_rejected(make_manager(members=[existing_member(1, "Alice")]), 'Team member already exists.')

    # CP05-E10: isolated [error] choice, Role / Blank role.
    def test_cp05_error_10(self):
        self.assert_rejected(make_manager(), 'Role must be non-empty text.', role="  ")

    # CP05-E11: isolated [error] choice, Role / Non-text role.
    def test_cp05_error_11(self):
        self.assert_rejected(make_manager(), 'Role must be non-empty text.', role=123)

    # CP05-E12: isolated [error] choice, Skills / Wrong container type.
    def test_cp05_error_12(self):
        self.assert_rejected(make_manager(), 'Skills must be a list.', skills="Python")

    # CP05-E13: isolated [error] choice, Skills / Blank skill.
    def test_cp05_error_13(self):
        self.assert_rejected(make_manager(), 'Invalid skill.', skills=[""])

    # CP05-E14: isolated [error] choice, Skills / Non-text skill.
    def test_cp05_error_14(self):
        self.assert_rejected(make_manager(), 'Invalid skill.', skills=[1])

    # CP05-E15: isolated [error] choice, Skills / Duplicate normalized skills.
    def test_cp05_error_15(self):
        self.assert_rejected(make_manager(), 'Duplicate skill.', skills=["Python", " Python "])

    # CP05-E16: isolated [error] choice, Available hours / Negative.
    def test_cp05_error_16(self):
        self.assert_rejected(make_manager(), 'Available hours cannot be negative.', hours=-1)

    # CP05-E17: isolated [error] choice, Available hours / Non-numeric.
    def test_cp05_error_17(self):
        self.assert_rejected(make_manager(), 'Available hours must be numeric.', hours="12")

    # CP05-E18: isolated [error] choice, Available hours / Boolean.
    def test_cp05_error_18(self):
        self.assert_rejected(make_manager(), 'Available hours must be numeric.', hours=True)

    # CP05-E19: isolated [error] choice, Available hours / Non-finite.
    def test_cp05_error_19(self):
        self.assert_rejected(make_manager(), 'Available hours must be finite.', hours=float("nan"))

    # CP05-V01: valid account data; Exact registered username, Non-empty role, Empty list, Zero.
    def test_cp05_valid_01(self):
        self.assert_registered(make_manager(), username='Alice', canonical="Alice", role='Developer', skills=[], hours=0)

    # CP05-V02: valid account data; Exact registered username, Non-empty role, Empty list, Positive finite.
    def test_cp05_valid_02(self):
        self.assert_registered(make_manager(), username='Alice', canonical="Alice", role='Developer', skills=[], hours=12.5)

    # CP05-V03: valid account data; Exact registered username, Non-empty role, One valid skill, Zero.
    def test_cp05_valid_03(self):
        self.assert_registered(make_manager(), username='Alice', canonical="Alice", role='Developer', skills=['Python'], hours=0)

    # CP05-V04: valid account data; Exact registered username, Non-empty role, One valid skill, Positive finite.
    def test_cp05_valid_04(self):
        self.assert_registered(make_manager(), username='Alice', canonical="Alice", role='Developer', skills=['Python'], hours=12.5)

    # CP05-V05: valid account data; Exact registered username, Non-empty role, Multiple distinct skills, Zero.
    def test_cp05_valid_05(self):
        self.assert_registered(make_manager(), username='Alice', canonical="Alice", role='Developer', skills=['Python', ' Git '], hours=0)

    # CP05-V06: valid account data; Exact registered username, Non-empty role, Multiple distinct skills, Positive finite.
    def test_cp05_valid_06(self):
        self.assert_registered(make_manager(), username='Alice', canonical="Alice", role='Developer', skills=['Python', ' Git '], hours=12.5)

    # CP05-V07: valid account data; Exact registered username, Surrounding spaces, Empty list, Zero.
    def test_cp05_valid_07(self):
        self.assert_registered(make_manager(), username='Alice', canonical="Alice", role=' Tester ', skills=[], hours=0)

    # CP05-V08: valid account data; Exact registered username, Surrounding spaces, Empty list, Positive finite.
    def test_cp05_valid_08(self):
        self.assert_registered(make_manager(), username='Alice', canonical="Alice", role=' Tester ', skills=[], hours=12.5)

    # CP05-V09: valid account data; Exact registered username, Surrounding spaces, One valid skill, Zero.
    def test_cp05_valid_09(self):
        self.assert_registered(make_manager(), username='Alice', canonical="Alice", role=' Tester ', skills=['Python'], hours=0)

    # CP05-V10: valid account data; Exact registered username, Surrounding spaces, One valid skill, Positive finite.
    def test_cp05_valid_10(self):
        self.assert_registered(make_manager(), username='Alice', canonical="Alice", role=' Tester ', skills=['Python'], hours=12.5)

    # CP05-V11: valid account data; Exact registered username, Surrounding spaces, Multiple distinct skills, Zero.
    def test_cp05_valid_11(self):
        self.assert_registered(make_manager(), username='Alice', canonical="Alice", role=' Tester ', skills=['Python', ' Git '], hours=0)

    # CP05-V12: valid account data; Exact registered username, Surrounding spaces, Multiple distinct skills, Positive finite.
    def test_cp05_valid_12(self):
        self.assert_registered(make_manager(), username='Alice', canonical="Alice", role=' Tester ', skills=['Python', ' Git '], hours=12.5)

    # CP05-V13: valid account data; Different case and surrounding spaces, Non-empty role, Empty list, Zero.
    def test_cp05_valid_13(self):
        self.assert_registered(make_manager(), username=' aLiCe ', canonical="Alice", role='Developer', skills=[], hours=0)

    # CP05-V14: valid account data; Different case and surrounding spaces, Non-empty role, Empty list, Positive finite.
    def test_cp05_valid_14(self):
        self.assert_registered(make_manager(), username=' aLiCe ', canonical="Alice", role='Developer', skills=[], hours=12.5)

    # CP05-V15: valid account data; Different case and surrounding spaces, Non-empty role, One valid skill, Zero.
    def test_cp05_valid_15(self):
        self.assert_registered(make_manager(), username=' aLiCe ', canonical="Alice", role='Developer', skills=['Python'], hours=0)

    # CP05-V16: valid account data; Different case and surrounding spaces, Non-empty role, One valid skill, Positive finite.
    def test_cp05_valid_16(self):
        self.assert_registered(make_manager(), username=' aLiCe ', canonical="Alice", role='Developer', skills=['Python'], hours=12.5)

    # CP05-V17: valid account data; Different case and surrounding spaces, Non-empty role, Multiple distinct skills, Zero.
    def test_cp05_valid_17(self):
        self.assert_registered(make_manager(), username=' aLiCe ', canonical="Alice", role='Developer', skills=['Python', ' Git '], hours=0)

    # CP05-V18: valid account data; Different case and surrounding spaces, Non-empty role, Multiple distinct skills, Positive finite.
    def test_cp05_valid_18(self):
        self.assert_registered(make_manager(), username=' aLiCe ', canonical="Alice", role='Developer', skills=['Python', ' Git '], hours=12.5)

    # CP05-V19: valid account data; Different case and surrounding spaces, Surrounding spaces, Empty list, Zero.
    def test_cp05_valid_19(self):
        self.assert_registered(make_manager(), username=' aLiCe ', canonical="Alice", role=' Tester ', skills=[], hours=0)

    # CP05-V20: valid account data; Different case and surrounding spaces, Surrounding spaces, Empty list, Positive finite.
    def test_cp05_valid_20(self):
        self.assert_registered(make_manager(), username=' aLiCe ', canonical="Alice", role=' Tester ', skills=[], hours=12.5)

    # CP05-V21: valid account data; Different case and surrounding spaces, Surrounding spaces, One valid skill, Zero.
    def test_cp05_valid_21(self):
        self.assert_registered(make_manager(), username=' aLiCe ', canonical="Alice", role=' Tester ', skills=['Python'], hours=0)

    # CP05-V22: valid account data; Different case and surrounding spaces, Surrounding spaces, One valid skill, Positive finite.
    def test_cp05_valid_22(self):
        self.assert_registered(make_manager(), username=' aLiCe ', canonical="Alice", role=' Tester ', skills=['Python'], hours=12.5)

    # CP05-V23: valid account data; Different case and surrounding spaces, Surrounding spaces, Multiple distinct skills, Zero.
    def test_cp05_valid_23(self):
        self.assert_registered(make_manager(), username=' aLiCe ', canonical="Alice", role=' Tester ', skills=['Python', ' Git '], hours=0)

    # CP05-V24: valid account data; Different case and surrounding spaces, Surrounding spaces, Multiple distinct skills, Positive finite.
    def test_cp05_valid_24(self):
        self.assert_registered(make_manager(), username=' aLiCe ', canonical="Alice", role=' Tester ', skills=['Python', ' Git '], hours=12.5)


if __name__ == "__main__":
    unittest.main()
