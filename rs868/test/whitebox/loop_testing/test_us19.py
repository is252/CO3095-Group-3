import unittest
import os

import source.bug as bug_module
from source.bug import Bug


class TestUS19LoopTesting(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_bugs.json"
        bug_module.BUG_FILE = self.test_file
        self.bug_manager = Bug()

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_get_bug_from_multiple_bugs(self):
        self.bug_manager.report_bug("Bug 1", "Description 1", 1)
        self.bug_manager.report_bug("Bug 2", "Description 2", 2)
        self.bug_manager.report_bug("Bug 3", "Description 3", 3)

        bug = self.bug_manager.get_bug(2)

        self.assertEqual(bug["title"], "Bug 2")

    def test_get_last_bug(self):
        self.bug_manager.report_bug("Bug 1", "Description 1", 1)
        self.bug_manager.report_bug("Bug 2", "Description 2", 2)

        bug = self.bug_manager.get_bug(2)

        self.assertEqual(bug["title"], "Bug 2")

    def test_bug_not_found_in_list(self):
        self.bug_manager.report_bug("Bug 1", "Description 1", 1)
        self.bug_manager.report_bug("Bug 2", "Description 2", 2)

        with self.assertRaises(ValueError):
            self.bug_manager.get_bug(99)

    def test_get_all_bugs_loop(self):
        self.bug_manager.report_bug("Bug 1", "Description 1", 1)
        self.bug_manager.report_bug("Bug 2", "Description 2", 2)
        self.bug_manager.report_bug("Bug 3", "Description 3", 3)

        bugs = self.bug_manager.get_all_bugs()

        self.assertEqual(len(bugs), 3)
        self.assertEqual(bugs[0]["title"], "Bug 1")
        self.assertEqual(bugs[2]["title"], "Bug 3")


if __name__ == "__main__":
    unittest.main()