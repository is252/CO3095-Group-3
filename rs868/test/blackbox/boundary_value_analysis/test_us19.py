
import unittest
import os

import source.bug as bug_module
from source.bug import Bug


class TestUS19BoundaryValueAnalysis(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_bugs.json"
        bug_module.BUG_FILE = self.test_file
        self.bug_manager = Bug()

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_title_one_character(self):
        bug = self.bug_manager.report_bug("A", "Valid description", 1)
        self.assertEqual(bug["title"], "A")

    def test_description_one_character(self):
        bug = self.bug_manager.report_bug("Valid title", "A", 1)
        self.assertEqual(bug["description"], "A")

    def test_title_with_whitespace_rejected(self):
        with self.assertRaises(ValueError):
            self.bug_manager.report_bug("   ", "Description", 1)

    def test_description_with_whitespace_rejected(self):
        with self.assertRaises(ValueError):
            self.bug_manager.report_bug("Title", "   ", 1)

    def test_project_id_zero_rejected(self):
        with self.assertRaises(ValueError):
            self.bug_manager.report_bug("Title", "Description", 0)

    def test_project_id_one_accepted(self):
        bug = self.bug_manager.report_bug("Title", "Description", 1)
        self.assertEqual(bug["project_id"], 1)

    def test_bug_id_zero_rejected(self):
        with self.assertRaises(ValueError):
            self.bug_manager.get_bug(0)

    def test_bug_id_one_retrieved(self):
        self.bug_manager.report_bug("Title", "Description", 1)
        bug = self.bug_manager.get_bug(1)
        self.assertEqual(bug["bug_id"], 1)


if __name__ == "__main__":
    unittest.main()
