
import unittest
import os
from unittest.mock import patch
from source import backlog


class TestUS22StatementTesting(unittest.TestCase):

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

    # US22: Test the empty backlog statement.
    def test_empty_backlog(self):
        backlog.save_backlog([])

        with patch("builtins.print") as mock_print:
            backlog.set_priority()

        mock_print.assert_any_call("\nThe backlog is currently empty.")

    # US22: Test invalid item ID statement.
    def test_invalid_item_id(self):
        with patch("builtins.input", return_value="abc"):
            with patch.object(backlog, "view_backlog"):
                with patch("builtins.print") as mock_print:
                    backlog.set_priority()

        mock_print.assert_any_call("Invalid ID. Please enter a number.")

    # US22: Test item not found statement.
    def test_item_not_found(self):
        with patch("builtins.input", return_value="99"):
            with patch.object(backlog, "view_backlog"):
                with patch("builtins.print") as mock_print:
                    backlog.set_priority()

        mock_print.assert_any_call("Backlog item not found.")

    # US22: Test invalid priority statement.
    def test_invalid_priority(self):
        with patch("builtins.input", side_effect=["1", "4"]):
            with patch.object(backlog, "view_backlog"):
                with patch("builtins.print") as mock_print:
                    backlog.set_priority()

        mock_print.assert_any_call(
            "Invalid priority. Please select 1, 2 or 3."
        )

    # US22: Test successful priority assignment statements.
    def test_valid_priority(self):
        with patch("builtins.input", side_effect=["1", "1"]):
            with patch.object(backlog, "view_backlog"):
                with patch("builtins.print") as mock_print:
                    backlog.set_priority()

        items = backlog.load_backlog()
        self.assertEqual(items[0]["priority"], 1)
        mock_print.assert_any_call("\nPriority updated successfully!")

    # US22: Test the empty prioritised backlog statement.
    def test_view_empty_backlog(self):
        backlog.save_backlog([])

        with patch("builtins.print") as mock_print:
            backlog.view_prioritised_backlog()

        mock_print.assert_any_call("The backlog is currently empty.")

    # US22: Test all priority display statements.
    def test_view_all_priority_levels(self):
        backlog.save_backlog([
            {"id": 1, "type": "Feature Request", "title": "High priority",
             "priority": 1},
            {"id": 2, "type": "Bug", "title": "Medium priority",
             "priority": 2},
            {"id": 3, "type": "Feature Request", "title": "Low priority",
             "priority": 3},
            {"id": 4, "type": "Bug", "title": "No priority"}
        ])

        with patch("builtins.print") as mock_print:
            backlog.view_prioritised_backlog()

        printed_output = str(mock_print.call_args_list)

        self.assertIn("High", printed_output)
        self.assertIn("Medium", printed_output)
        self.assertIn("Low", printed_output)
        self.assertIn("Not assigned", printed_output)
