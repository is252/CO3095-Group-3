
import unittest
from unittest.mock import patch
import json
import os
from io import StringIO

from source.backlog import add_backlog_item


class TestUS21BranchTesting(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_backlog.json"

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def run_add_item(self, inputs):
        with patch("source.backlog.BACKLOG_FILE", self.test_file):
            with patch("builtins.input", side_effect=inputs):
                with patch("sys.stdout", new=StringIO()) as output:
                    add_backlog_item()
                    return output.getvalue()

    def test_feature_request_branch(self):
        output = self.run_add_item([
            "1", "Calendar feature", "Show project deadlines"
        ])

        with open(self.test_file, "r") as file:
            backlog = json.load(file)

        self.assertEqual(backlog[0]["type"], "Feature Request")
        self.assertIn("Backlog item added successfully!", output)

    def test_bug_branch(self):
        output = self.run_add_item([
            "2", "Login bug", "Fix the login button"
        ])

        with open(self.test_file, "r") as file:
            backlog = json.load(file)

        self.assertEqual(backlog[0]["type"], "Bug")
        self.assertIn("Backlog item added successfully!", output)

    def test_invalid_choice_branch(self):
        output = self.run_add_item(["5"])

        self.assertIn("Invalid choice", output)
        self.assertFalse(os.path.exists(self.test_file))


if __name__ == "__main__":
    unittest.main()
