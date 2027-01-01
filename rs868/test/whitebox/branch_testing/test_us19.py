import unittest
import os

import source.bug as bug_module
from source.bug import Bug


class TestUS19BranchTesting(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_bugs.json"
        bug_module.BUG_FILE = self.test_file
        self.bug_manager = Bug()

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_valid_bug_details(self):
        bug = self.bug_manager.report_bug(
            "Login error", "Unable to log in", 1
        )
        self.assertEqual(bug["title"], "Login error")

    def test_invalid_title_type(self):
        with self.assertRaises(ValueError):
            self.bug_manager.report_bug(
                123, "Description", 1
            )

    def test_invalid_description_type(self):
        with self.assertRaises(ValueError):
            self.bug_manager.report_bug(
                "Login error", None, 1
            )

    def test_invalid_project_id_type(self):
        with self.assertRaises(ValueError):
            self.bug_manager.report_bug(
                "Login error", "Description", "abc"
            )

    def test_bug_found(self):
        self.bug_manager.report_bug(
            "Login error", "Unable to log in", 1
        )

        bug = self.bug_manager.get_bug(1)
        self.assertEqual(bug["bug_id"], 1)

    def test_bug_not_found(self):
        with self.assertRaises(ValueError):
            self.bug_manager.get_bug(99)


if __name__ == "__main__":
    unittest.main()