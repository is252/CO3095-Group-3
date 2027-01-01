import unittest
from unittest.mock import patch
import json
import os

from source.backlog import add_backlog_item


class TestUS21CategoryPartition(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_backlog.json"

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def run_test_case(self, inputs, expected_success):
        with patch("source.backlog.BACKLOG_FILE", self.test_file):
            with patch("builtins.input", side_effect=inputs):
                add_backlog_item()

        if expected_success:
            with open(self.test_file, "r") as file:
                backlog = json.load(file)

            self.assertEqual(len(backlog), 1)
        else:
            self.assertFalse(os.path.exists(self.test_file))

    def test_valid_feature_request(self):
        self.run_test_case(
            ["1", "Calendar feature", "Show project deadlines"],
            True
        )

    def test_valid_bug(self):
        self.run_test_case(
            ["2", "Login bug", "Login button does not work"],
            True
        )

    def test_invalid_type(self):
        self.run_test_case(
            ["5"],
            False
        )

    def test_empty_title(self):
        self.run_test_case(
            ["1", "", "Valid description"],
            False
        )

    def test_empty_description(self):
        self.run_test_case(
            ["1", "Valid title", ""],
            False
        )

    def test_whitespace_title(self):
        self.run_test_case(
            ["1", "   ", "Valid description"],
            False
        )

    def test_whitespace_description(self):
        self.run_test_case(
            ["1", "Valid title", "   "],
            False
        )


if __name__ == "__main__":
    unittest.main()