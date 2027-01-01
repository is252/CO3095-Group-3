import unittest
import os

import source.bug as bug_module
from source.bug import Bug


class TestUS20EquivalencePartitioning(unittest.TestCase):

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

    def test_valid_critical_severity(self):
        bug = self.bug_manager.set_severity(1, "Critical")
        self.assertEqual(bug["severity"], "Critical")

    def test_valid_high_severity(self):
        bug = self.bug_manager.set_severity(1, "High")
        self.assertEqual(bug["severity"], "High")

    def test_valid_medium_severity(self):
        bug = self.bug_manager.set_severity(1, "Medium")
        self.assertEqual(bug["severity"], "Medium")

    def test_valid_low_severity(self):
        bug = self.bug_manager.set_severity(1, "Low")
        self.assertEqual(bug["severity"], "Low")

    def test_invalid_severity(self):
        with self.assertRaises(ValueError):
            self.bug_manager.set_severity(1, "Urgent")

    def test_non_string_severity(self):
        with self.assertRaises(ValueError):
            self.bug_manager.set_severity(1, 123)

    def test_nonexistent_bug(self):
        with self.assertRaises(ValueError):
            self.bug_manager.set_severity(99, "High")


if __name__ == "__main__":
    unittest.main()