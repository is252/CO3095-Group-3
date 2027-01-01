import unittest
import os

import source.bug as bug_module
from source.bug import Bug


class TestUS20BranchTesting(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_bugs.json"
        bug_module.BUG_FILE = self.test_file
        self.bug_manager = Bug()

        self.bug_manager.report_bug(
            "Login error",
            "Unable to log in",
            1
        )

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_valid_bug_and_severity(self):
        bug = self.bug_manager.set_severity(1, "Critical")
        self.assertEqual(bug["severity"], "Critical")

    def test_invalid_bug_id_type(self):
        with self.assertRaises(ValueError):
            self.bug_manager.set_severity("abc", "High")

    def test_invalid_severity_type(self):
        with self.assertRaises(ValueError):
            self.bug_manager.set_severity(1, None)

    def test_invalid_severity_value(self):
        with self.assertRaises(ValueError):
            self.bug_manager.set_severity(1, "Urgent")

    def test_nonexistent_bug(self):
        with self.assertRaises(ValueError):
            self.bug_manager.set_severity(99, "High")

    def test_severity_case_normalisation(self):
        bug = self.bug_manager.set_severity(1, "critical")
        self.assertEqual(bug["severity"], "Critical")


if __name__ == "__main__":
    unittest.main()