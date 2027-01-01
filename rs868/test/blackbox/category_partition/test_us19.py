
import unittest
import os

import source.bug as bug_module
from source.bug import Bug


class TestUS19CategoryPartition(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_bugs.json"
        bug_module.BUG_FILE = self.test_file
        self.bug_manager = Bug()

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_valid_bug_details(self):
        bug = self.bug_manager.report_bug(
            "Login issue", "Login page crashes", 1
        )
        self.assertEqual(bug["title"], "Login issue")

    def test_empty_title(self):
        with self.assertRaises(ValueError):
            self.bug_manager.report_bug("", "Description", 1)

    def test_empty_description(self):
        with self.assertRaises(ValueError):
            self.bug_manager.report_bug("Title", "", 1)

    def test_invalid_title_type(self):
        with self.assertRaises(ValueError):
            self.bug_manager.report_bug(123, "Description", 1)

    def test_invalid_description_type(self):
        with self.assertRaises(ValueError):
            self.bug_manager.report_bug("Title", 123, 1)

    def test_invalid_project_id_type(self):
        with self.assertRaises(ValueError):
            self.bug_manager.report_bug("Title", "Description", "one")

    def test_multiple_bugs(self):
        self.bug_manager.report_bug("Bug 1", "First bug", 1)
        self.bug_manager.report_bug("Bug 2", "Second bug", 2)

        self.assertEqual(len(self.bug_manager.get_all_bugs()), 2)

    def test_retrieve_all_bugs_empty(self):
        self.assertEqual(self.bug_manager.get_all_bugs(), [])


if __name__ == "__main__":
    unittest.main()
