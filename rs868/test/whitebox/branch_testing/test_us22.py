
import unittest
import os
from unittest.mock import patch
from source import backlog


class TestUS22BranchTesting(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_backlog.json"
        self.patcher = patch.object(backlog, "BACKLOG_FILE", self.test_file)
        self.patcher.start()

        if os.path.exists(self.test_file):
            os.remove(self.test_file)

        backlog.save_backlog([
            {"id": 1, "type": "Feature Request", "title": "Add calendar"},
            {"id": 2, "type": "Bug", "title": "Fix login"}
        ])

    def tearDown(self):
        self.patcher.stop()
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    # US22: Test the empty backlog branch.
    def test_empty_backlog_branch(self):
        backlog.save_backlog([])

        with patch("builtins.print") as mock_print:
            backlog.set_priority()

        mock_print.assert_any_call("\nThe backlog is currently empty.")

    # US22: Test the invalid ID branch.
    def test_invalid_id_branch(self):
        with patch("builtins.input", return_value="abc"):
            with patch.object(backlog, "view_backlog"):
                with patch("builtins.print") as mock_print:
                    backlog.set_priority()

        mock_print.assert_any_call("Invalid ID. Please enter a number.")

    # US22: Test the item not found branch.
    def test_item_not_found_branch(self):
        with patch("builtins.input", return_value="99"):
            with patch.object(backlog, "view_backlog"):
                with patch("builtins.print") as mock_print:
                    backlog.set_priority()

        mock_print.assert_any_call("Backlog item not found.")

    # US22: Test the valid priority branch.
    def test_valid_priority_branch(self):
        with patch("builtins.input", side_effect=["1", "1"]):
            with patch.object(backlog, "view_backlog"):
                backlog.set_priority()

        self.assertEqual(backlog.load_backlog()[0]["priority"], 1)

    # US22: Test the invalid priority branch.
    def test_invalid_priority_branch(self):
        with patch("builtins.input", side_effect=["1", "4"]):
            with patch.object(backlog, "view_backlog"):
                with patch("builtins.print") as mock_print:
                    backlog.set_priority()

        mock_print.assert_any_call(
            "Invalid priority. Please select 1, 2 or 3."
        )

    # US22: Test the assigned priority branches.
    def test_priority_display_branches(self):
        backlog.save_backlog([
            {"id": 1, "type": "Bug", "title": "High", "priority": 1},
            {"id": 2, "type": "Bug", "title": "Medium", "priority": 2},
            {"id": 3, "type": "Bug", "title": "Low", "priority": 3},
            {"id": 4, "type": "Bug", "title": "Unassigned"}
        ])

        with patch("builtins.print") as mock_print:
            backlog.view_prioritised_backlog()

        output = str(mock_print.call_args_list)

        self.assertIn("High", output)
        self.assertIn("Medium", output)
        self.assertIn("Low", output)
        self.assertIn("Not assigned", output)
