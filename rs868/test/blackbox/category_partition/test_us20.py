import unittest
import os

import source.bug as bug_module
from source.bug import Bug


class TestUS20CategoryPartition(unittest.TestCase):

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

    def test_severity_category(self):
        categories = {
            "Critical": "Critical",
            "High": "High",
            "Medium": "Medium",
            "Low": "Low"
        }

        for severity, expected in categories.items():
            with self.subTest(severity=severity):
                bug = self.bug_manager.set_severity(1, severity)
                self.assertEqual(bug["severity"], expected)

    def test_invalid_severity_categories(self):
        invalid_categories = [
            "Urgent",
            "Very High",
            "Minor",
            "None",
            ""
        ]

        for severity in invalid_categories:
            with self.subTest(severity=severity):
                with self.assertRaises(ValueError):
                    self.bug_manager.set_severity(1, severity)

    def test_bug_id_categories(self):
        invalid_ids = [0, -1, "abc", None, 1.5, True]

        for bug_id in invalid_ids:
            with self.subTest(bug_id=bug_id):
                with self.assertRaises(ValueError):
                    self.bug_manager.set_severity(bug_id, "High")

    def test_severity_type_categories(self):
        invalid_types = [123, None, [], {}, True]

        for severity in invalid_types:
            with self.subTest(severity=severity):
                with self.assertRaises(ValueError):
                    self.bug_manager.set_severity(1, severity)


if __name__ == "__main__":
    unittest.main()