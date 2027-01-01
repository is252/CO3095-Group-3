import unittest
import os
import random

import source.bug as bug_module
from source.bug import Bug


class TestUS20RandomTesting(unittest.TestCase):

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

    def test_random_valid_severities(self):
        severities = ["Critical", "High", "Medium", "Low"]

        for i in range(30):
            severity = random.choice(severities)

            with self.subTest(i=i):
                bug = self.bug_manager.set_severity(1, severity)
                self.assertEqual(bug["severity"], severity)

    def test_random_invalid_severities(self):
        invalid_severities = [
            "Urgent", "Minor", "Very High", "Unknown",
            "", "Severe", "Not applicable"
        ]

        for severity in invalid_severities:
            with self.subTest(severity=severity):
                with self.assertRaises(ValueError):
                    self.bug_manager.set_severity(1, severity)

    def test_random_bug_ids(self):
        invalid_ids = [0, -1, -50, "abc", None, 1.5, True]

        for bug_id in invalid_ids:
            with self.subTest(bug_id=bug_id):
                with self.assertRaises(ValueError):
                    self.bug_manager.set_severity(bug_id, "High")


if __name__ == "__main__":
    unittest.main()