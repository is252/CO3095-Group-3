import unittest
import os

import source.bug as bug_module
from source.bug import Bug


class TestUS20BoundaryValueAnalysis(unittest.TestCase):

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

    def test_lowest_valid_bug_id(self):
        bug = self.bug_manager.set_severity(1, "Low")
        self.assertEqual(bug["severity"], "Low")

    def test_bug_id_zero(self):
        with self.assertRaises(ValueError):
            self.bug_manager.set_severity(0, "High")

    def test_negative_bug_id(self):
        with self.assertRaises(ValueError):
            self.bug_manager.set_severity(-1, "High")

    def test_empty_severity(self):
        with self.assertRaises(ValueError):
            self.bug_manager.set_severity(1, "")

    def test_whitespace_severity(self):
        with self.assertRaises(ValueError):
            self.bug_manager.set_severity(1, "   ")

    def test_severity_with_surrounding_spaces(self):
        bug = self.bug_manager.set_severity(1, " High ")
        self.assertEqual(bug["severity"], "High")

    def test_severity_case_normalisation(self):
        bug = self.bug_manager.set_severity(1, "critical")
        self.assertEqual(bug["severity"], "Critical")

    def test_bug_id_wrong_type(self):
        with self.assertRaises(ValueError):
            self.bug_manager.set_severity("1", "High")


if __name__ == "__main__":
    unittest.main()