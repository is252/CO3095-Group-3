
import unittest
from unittest.mock import patch
import os

from source.backlog import add_backlog_item


class TestUS21ConditionTesting(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_backlog.json"

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def run_add_item(self, inputs):
        with patch("source.backlog.BACKLOG_FILE", self.test_file):
            with patch("builtins.input", side_effect=inputs):
                add_backlog_item()

    def test_valid_title_and_description(self):
        self.run_add_item(["1", "Calendar feature", "Show deadlines"])

        self.assertTrue(os.path.exists(self.test_file))

    def test_empty_title_valid_description(self):
        self.run_add_item(["1", "", "Show deadlines"])

        self.assertFalse(os.path.exists(self.test_file))

    def test_valid_title_empty_description(self):
        self.run_add_item(["1", "Calendar feature", ""])

        self.assertFalse(os.path.exists(self.test_file))

    def test_empty_title_and_description(self):
        self.run_add_item(["1", "", ""])

        self.assertFalse(os.path.exists(self.test_file))

    def test_whitespace_title_valid_description(self):
        self.run_add_item(["1", "   ", "Show deadlines"])

        self.assertFalse(os.path.exists(self.test_file))

    def test_valid_title_whitespace_description(self):
        self.run_add_item(["1", "Calendar feature", "   "])

        self.assertFalse(os.path.exists(self.test_file))


if __name__ == "__main__":
    unittest.main()
