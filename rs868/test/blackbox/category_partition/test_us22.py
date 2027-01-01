
import unittest
import os
from unittest.mock import patch
from source import backlog


class TestUS22CategoryPartition(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_backlog.json"
        self.patcher = patch.object(backlog, "BACKLOG_FILE", self.test_file)
        self.patcher.start()

        if os.path.exists(self.test_file):
            os.remove(self.test_file)

        backlog.save_backlog([
            {
                "id": 1,
                "type": "Feature Request",
                "title": "Add calendar",
                "description": "Create a calendar feature"
            },
            {
                "id": 2,
                "type": "Bug",
                "title": "Fix login",
                "description": "Fix the login issue"
            }
        ])

    def tearDown(self):
        self.patcher.stop()
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    # US22: Valid high priority category.
    def test_high_priority(self):
        with patch("builtins.input", side_effect=["1", "1"]):
            backlog.set_priority()

        items = backlog.load_backlog()
        self.assertEqual(items[0]["priority"], 1)

    # US22: Valid medium priority category.
    def test_medium_priority(self):
        with patch("builtins.input", side_effect=["1", "2"]):
            backlog.set_priority()

        items = backlog.load_backlog()
        self.assertEqual(items[0]["priority"], 2)

    # US22: Valid low priority category.
    def test_low_priority(self):
        with patch("builtins.input", side_effect=["1", "3"]):
            backlog.set_priority()

        items = backlog.load_backlog()
        self.assertEqual(items[0]["priority"], 3)

    # US22: Invalid priority category.
    def test_invalid_priority(self):
        with patch("builtins.input", side_effect=["1", "4"]):
            backlog.set_priority()

        items = backlog.load_backlog()
        self.assertNotIn("priority", items[0])

    # US22: Invalid backlog item ID category.
    def test_invalid_backlog_id(self):
        with patch("builtins.input", side_effect=["99", "1"]):
            backlog.set_priority()

        items = backlog.load_backlog()
        self.assertNotIn("priority", items[0])

    # US22: Non-numeric priority category.
    def test_non_numeric_priority(self):
        with patch("builtins.input", side_effect=["1", "abc"]):
            backlog.set_priority()

        items = backlog.load_backlog()
        self.assertNotIn("priority", items[0])
