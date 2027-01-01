import unittest
import os

import source.bug as bug_module
from source.bug import Bug


class TestUS19StatementTesting(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_bugs.json"
        bug_module.BUG_FILE = self.test_file
        self.bug_manager = Bug()

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_load_bugs_when_file_does_not_exist(self):
        self.assertEqual(self.bug_manager.bugs, [])

    def test_report_bug(self):
        bug = self.bug_manager.report_bug(
            "Login error",
            "Unable to log in",
            1
        )

        self.assertEqual(bug["bug_id"], 1)
        self.assertEqual(bug["title"], "Login error")

    def test_get_bug(self):
        self.bug_manager.report_bug(
            "Login error",
            "Unable to log in",
            1
        )

        bug = self.bug_manager.get_bug(1)

        self.assertEqual(bug["title"], "Login error")

    def test_get_all_bugs(self):
        self.bug_manager.report_bug("Bug 1", "Description 1", 1)
        self.bug_manager.report_bug("Bug 2", "Description 2", 2)

        bugs = self.bug_manager.get_all_bugs()

        self.assertEqual(len(bugs), 2)


if __name__ == "__main__":
    unittest.main()