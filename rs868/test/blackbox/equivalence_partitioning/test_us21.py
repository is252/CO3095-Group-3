import unittest
from unittest.mock import patch
import json
import os

from source.backlog import add_backlog_item


class TestUS21EquivalencePartitioning(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_backlog.json"

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    @patch("source.backlog.BACKLOG_FILE", "test_backlog.json")
    @patch("builtins.input", side_effect=[
        "1",
        "Add calendar feature",
        "Allow users to view deadlines"
    ])
    def test_valid_feature_request(self, mock_input):
        add_backlog_item()

        with open(self.test_file, "r") as file:
            backlog = json.load(file)

        self.assertEqual(backlog[0]["type"], "Feature Request")
        self.assertEqual(backlog[0]["title"], "Add calendar feature")

    @patch("source.backlog.BACKLOG_FILE", "test_backlog.json")
    @patch("builtins.input", side_effect=[
        "2",
        "Login bug",
        "Login button does not work"
    ])
    def test_valid_bug(self, mock_input):
        add_backlog_item()

        with open(self.test_file, "r") as file:
            backlog = json.load(file)

        self.assertEqual(backlog[0]["type"], "Bug")

    @patch("builtins.input", side_effect=["5"])
    def test_invalid_item_type(self, mock_input):
        with patch("source.backlog.BACKLOG_FILE", "test_backlog.json"):
            add_backlog_item()

        self.assertFalse(os.path.exists(self.test_file))

    @patch("builtins.input", side_effect=["1", "", "Some description"])
    def test_empty_title(self, mock_input):
        with patch("source.backlog.BACKLOG_FILE", "test_backlog.json"):
            add_backlog_item()

        self.assertFalse(os.path.exists(self.test_file))

    @patch("builtins.input", side_effect=["1", "Some title", ""])
    def test_empty_description(self, mock_input):
        with patch("source.backlog.BACKLOG_FILE", "test_backlog.json"):
            add_backlog_item()

        self.assertFalse(os.path.exists(self.test_file))


if __name__ == "__main__":
    unittest.main()


