import unittest
import os

import source.bug as bug_module
from source.bug import Bug


class TestUS20LoopTesting(unittest.TestCase):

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

    def test_assign_each_severity(self):
        severities = ["Critical", "High", "Medium", "Low"]

        for severity in severities:
            with self.subTest(severity=severity):
                bug = self.bug_manager.set_severity(1, severity)
                self.assertEqual(bug["severity"], severity)

    def test_update_severity_multiple_times(self):
        severities = ["Low", "Medium", "High", "Critical"]

        for severity in severities:
            with self.subTest(severity=severity):
                bug = self.bug_manager.set_severity(1, severity)
                self.assertEqual(bug["severity"], severity)

    def test_multiple_bugs_severity(self):
        self.bug_manager.report_bug("Bug 2", "Description 2", 2)
        self.bug_manager.report_bug("Bug 3", "Description 3", 3)

        severities = ["Critical", "High", "Low"]

        for bug_id, severity in enumerate(severities, start=1):
            with self.subTest(bug_id=bug_id):
                bug = self.bug_manager.set_severity(bug_id, severity)
                self.assertEqual(bug["severity"], severity)


if __name__ == "__main__":
    unittest.main()