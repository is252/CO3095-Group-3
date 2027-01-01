
import unittest
import os
from unittest.mock import patch
from source import backlog


class TestUS22ConditionTesting(unittest.TestCase):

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

    # US22: Test when the backlog is empty.
    def test_empty_backlog_condition(self):
        backlog.save_backlog([])

        with patch("builtins.print"):
            backlog.set_priority()

        self.assertEqual(backlog.load_backlog(), [])

    # US22: Test when the backlog contains items.
    def test_non_empty_backlog_condition(self):
        with patch("builtins.input", side_effect=["1", "1"]):
            with patch.object(backlog, "view_backlog"):
                backlog.set_priority()

        self.assertEqual(backlog.load_backlog()[0]["priority"], 1)

    # US22: Test when the selected item exists.
    def test_item_exists_condition(self):
        with patch("builtins.input", side_effect=["1", "2"]):
            with patch.object(backlog, "view_backlog"):
                backlog.set_priority()

        self.assertEqual(backlog.load_backlog()[0]["priority"], 2)

    # US22: Test when the selected item does not exist.
    def test_item_does_not_exist_condition(self):
        with patch("builtins.input", return_value="99"):
            with patch.object(backlog, "view_backlog"):
                with patch("builtins.print"):
                    backlog.set_priority()

        self.assertNotIn("priority", backlog.load_backlog()[0])

    # US22: Test when priority is valid.
    def test_valid_priority_condition(self):
        with patch("builtins.input", side_effect=["1", "3"]):
            with patch.object(backlog, "view_backlog"):
                backlog.set_priority()

        self.assertEqual(backlog.load_backlog()[0]["priority"], 3)

    # US22: Test when priority is invalid.
    def test_invalid_priority_condition(self):
        with patch("builtins.input", side_effect=["1", "4"]):
            with patch.object(backlog, "view_backlog"):
                with patch("builtins.print"):
                    backlog.set_priority()

        self.assertNotIn("priority", backlog.load_backlog()[0])

    # US22: Test when an item has an assigned priority.
    def test_assigned_priority_condition(self):
        backlog.save_backlog([
            {"id": 1, "type": "Feature Request", "title": "Add calendar",
             "priority": 1}
        ])

        with patch("builtins.print") as mock_print:
            backlog.view_prioritised_backlog()

        self.assertIn("High", str(mock_print.call_args_list))

    # US22: Test when an item has no assigned priority.
    def test_unassigned_priority_condition(self):
        backlog.save_backlog([
            {"id": 1, "type": "Feature Request", "title": "Add calendar"}
        ])

        with patch("builtins.print") as mock_print:
            backlog.view_prioritised_backlog()

        self.assertIn("Not assigned", str(mock_print.call_args_list))
