
import unittest
from unittest.mock import patch
import json
import os
from io import StringIO

from source.backlog import view_backlog


class TestUS21LoopTesting(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_backlog.json"

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def create_backlog(self, items):
        with open(self.test_file, "w") as file:
            json.dump(items, file)

    @patch("source.backlog.BACKLOG_FILE", "test_backlog.json")
    def test_loop_with_zero_items(self):
        self.create_backlog([])

        with patch("sys.stdout", new=StringIO()) as output:
            view_backlog()

        self.assertIn(
            "The backlog is currently empty.",
            output.getvalue()
        )

    @patch("source.backlog.BACKLOG_FILE", "test_backlog.json")
    def test_loop_with_one_item(self):
        self.create_backlog([
            {
                "id": 1,
                "type": "Feature Request",
                "title": "Calendar feature",
                "description": "Show project deadlines"
            }
        ])

        with patch("sys.stdout", new=StringIO()) as output:
            view_backlog()

        self.assertIn("Calendar feature", output.getvalue())

    @patch("source.backlog.BACKLOG_FILE", "test_backlog.json")
    def test_loop_with_multiple_items(self):
        self.create_backlog([
            {
                "id": 1,
                "type": "Feature Request",
                "title": "Calendar feature",
                "description": "Show project deadlines"
            },
            {
                "id": 2,
                "type": "Bug",
                "title": "Login bug",
                "description": "Fix the login button"
            },
            {
                "id": 3,
                "type": "Feature Request",
                "title": "Search feature",
                "description": "Allow users to search tasks"
            }
        ])

        with patch("sys.stdout", new=StringIO()) as output:
            view_backlog()

        displayed_output = output.getvalue()

        self.assertIn("Calendar feature", displayed_output)
        self.assertIn("Login bug", displayed_output)
        self.assertIn("Search feature", displayed_output)

        self.assertEqual(displayed_output.count("ID:"), 3)


if __name__ == "__main__":
    unittest.main()
