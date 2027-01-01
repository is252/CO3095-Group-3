import unittest
from unittest.mock import patch
import json
import os

from source.backlog import add_backlog_item


class TestUS21BoundaryValueAnalysis(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_backlog.json"

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    @patch("source.backlog.BACKLOG_FILE", "test_backlog.json")
    @patch("builtins.input", side_effect=["1", "A", "B"])
    def test_single_character_title_and_description(self, mock_input):
        add_backlog_item()

        with open(self.test_file, "r") as file:
            backlog = json.load(file)

        self.assertEqual(backlog[0]["title"], "A")
        self.assertEqual(backlog[0]["description"], "B")

    @patch("builtins.input", side_effect=["1", " ", "Description"])
    def test_title_containing_only_spaces(self, mock_input):
        with patch("source.backlog.BACKLOG_FILE", "test_backlog.json"):
            add_backlog_item()

        self.assertFalse(os.path.exists(self.test_file))

    @patch("builtins.input", side_effect=["1", "Title", " "])
    def test_description_containing_only_spaces(self, mock_input):
        with patch("source.backlog.BACKLOG_FILE", "test_backlog.json"):
            add_backlog_item()

        self.assertFalse(os.path.exists(self.test_file))

    @patch("builtins.input", side_effect=["1", "", "Description"])
    def test_empty_title(self, mock_input):
        with patch("source.backlog.BACKLOG_FILE", "test_backlog.json"):
            add_backlog_item()

        self.assertFalse(os.path.exists(self.test_file))

    @patch("builtins.input", side_effect=["1", "Title", ""])
    def test_empty_description(self, mock_input):
        with patch("source.backlog.BACKLOG_FILE", "test_backlog.json"):
            add_backlog_item()

        self.assertFalse(os.path.exists(self.test_file))


if __name__ == "__main__":
    unittest.main()