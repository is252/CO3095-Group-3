import unittest
import os

import source.bug as bug_module
from source.bug import Bug


class TestUS20StatementTesting(unittest.TestCase):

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

    def test_set_severity(self):
        bug = self.bug_manager.set_severity(1, "Critical")
        self.assertEqual(bug["severity"], "Critical")

    def test_update_severity(self):
        self.bug_manager.set_severity(1, "Low")
        bug = self.bug_manager.set_severity(1, "High")

        self.assertEqual(bug["severity"], "High")

    def test_get_bug_after_setting_severity(self):
        self.bug_manager.set_severity(1, "Medium")
        bug = self.bug_manager.get_bug(1)

        self.assertEqual(bug["severity"], "Medium")


if __name__ == "__main__":
    unittest.main()