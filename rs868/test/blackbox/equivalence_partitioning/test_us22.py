
import unittest
import os
from unittest.mock import patch
from source import backlog


class TestUS22EquivalencePartitioning(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_backlog.json"
        self.patcher = patch.object(backlog, "BACKLOG_FILE", self.test_file)
        self.patcher.start()

        if os.path.exists(self.test_file):
            os.remove(self.test_file)

        backlog.save_backlog([
            {"id": 1, "type": "Feature Request", "title": "Add calendar",
             "description": "Create a calendar feature"},
            {"id": 2, "type": "Bug", "title": "Fix login",
             "description": "Fix the login issue"}
        ])

    def tearDown(self):
        self.patcher.stop()
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    # US22: Test that a valid priority can be assigned to a backlog item.
    def test_valid_priority(self):
        with patch("builtins.input", side_effect=["1", "1"]):
            backlog.set_priority()

        items = backlog.load_backlog()
        self.assertEqual(items[0]["priority"], 1)

    # US22: Test that an invalid backlog item ID is rejected.
    def test_invalid_item_id(self):
        with patch("builtins.input", side_effect=["99", "1"]):
            backlog.set_priority()

        items = backlog.load_backlog()
        self.assertNotIn("priority", items[0])

    # US22: Test that a non-numeric backlog item ID is rejected.
    def test_non_numeric_item_id(self):
        with patch("builtins.input", side_effect=["abc", "1"]):
            backlog.set_priority()

        items = backlog.load_backlog()
        self.assertNotIn("priority", items[0])

    # US22: Test that the prioritised backlog can be viewed.
    def test_view_prioritised_backlog(self):
        with patch("builtins.input", return_value=""):
            backlog.view_prioritised_backlog()
