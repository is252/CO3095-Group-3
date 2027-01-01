import unittest
import os

import source.bug as bug_module
from source.bug import Bug


class TestUS19ConditionTesting(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_bugs.json"
        bug_module.BUG_FILE = self.test_file
        self.bug_manager = Bug()

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_empty_title(self):
        with self.assertRaises(ValueError):
            self.bug_manager.report_bug("", "Description", 1)

    def test_valid_title(self):
        bug = self.bug_manager.report_bug(
            "Login error", "Description", 1
        )
        self.assertEqual(bug["title"], "Login error")

    def test_empty_description(self):
        with self.assertRaises(ValueError):
            self.bug_manager.report_bug("Login error", "", 1)

    def test_valid_description(self):
        bug = self.bug_manager.report_bug(
            "Login error", "Unable to log in", 1
        )
        self.assertEqual(bug["description"], "Unable to log in")

    def test_invalid_project_id(self):
        with self.assertRaises(ValueError):
            self.bug_manager.report_bug(
                "Login error", "Description", 0
            )

    def test_valid_project_id(self):
        bug = self.bug_manager.report_bug(
            "Login error", "Description", 1
        )
        self.assertEqual(bug["project_id"], 1)

    def test_invalid_bug_id(self):
        with self.assertRaises(ValueError):
            self.bug_manager.get_bug(0)

    def test_bug_not_found(self):
        with self.assertRaises(ValueError):
            self.bug_manager.get_bug(999)


if __name__ == "__main__":
    unittest.main()