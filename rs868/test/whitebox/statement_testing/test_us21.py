
import unittest
from unittest.mock import patch
import json
import os
from io import StringIO

from source.backlog import add_backlog_item, view_backlog


class TestUS21StatementTesting(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_backlog.json"

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    @patch("source.backlog.BACKLOG_FILE", "test_backlog.json")
    @patch("builtins.input", side_effect=[
        "1",
        "Calendar feature",
        "Allow users to view deadlines"
    ])
    def test_add_backlog_item(self, mock_input):
        add_backlog_item()

        with open(self.test_file, "r") as file:
            backlog = json.load(file)

        self.assertEqual(len(backlog), 1)
        self.assertEqual(backlog[0]["id"], 1)
        self.assertEqual(backlog[0]["type"], "Feature Request")

    @patch("source.backlog.BACKLOG_FILE", "test_backlog.json")
    def test_view_backlog(self):
        sample_backlog = [
            {
                "id": 1,
                "type": "Feature Request",
                "title": "Calendar feature",
                "description": "Allow users to view deadlines"
            }
        ]

        with open(self.test_file, "w") as file:
            json.dump(sample_backlog, file)

        with patch("sys.stdout", new=StringIO()) as output:
            view_backlog()

        displayed_output = output.getvalue()

        self.assertIn("Calendar feature", displayed_output)
        self.assertIn("Feature Request", displayed_output)
        self.assertIn("Allow users to view deadlines", displayed_output)

    @patch("source.backlog.BACKLOG_FILE", "test_backlog.json")
    def test_view_empty_backlog(self):
        with patch("sys.stdout", new=StringIO()) as output:
            view_backlog()

        self.assertIn(
            "The backlog is currently empty.",
            output.getvalue()
        )


if __name__ == "__main__":
    unittest.main()
