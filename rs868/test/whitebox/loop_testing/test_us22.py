
import unittest
import os
from unittest.mock import patch
from source import backlog


class TestUS22LoopTesting(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_backlog.json"
        self.patcher = patch.object(backlog, "BACKLOG_FILE", self.test_file)
        self.patcher.start()

        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def tearDown(self):
        self.patcher.stop()
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    # US22: Test a loop with no backlog items.
    def test_loop_zero_items(self):
        backlog.save_backlog([])

        with patch("builtins.print"):
            backlog.view_prioritised_backlog()

    # US22: Test a loop with one backlog item.
    def test_loop_one_item(self):
        backlog.save_backlog([
            {"id": 1, "type": "Bug", "title": "Fix login", "priority": 1}
        ])

        with patch("builtins.print") as mock_print:
            backlog.view_prioritised_backlog()

        self.assertTrue(mock_print.called)
        self.assertEqual(mock_print.call_count, 6)

    # US22: Test a loop with multiple backlog items.
    def test_loop_multiple_items(self):
        backlog.save_backlog([
            {"id": 1, "type": "Bug", "title": "Fix login", "priority": 3},
            {"id": 2, "type": "Feature Request", "title": "Add calendar",
             "priority": 1},
            {"id": 3, "type": "Bug", "title": "Fix search", "priority": 2}
        ])

        with patch("builtins.print") as mock_print:
            backlog.view_prioritised_backlog()

        self.assertEqual(mock_print.call_count, 16)

        printed_output = str(mock_print.call_args_list)
        self.assertLess(
            printed_output.find("Add calendar"),
            printed_output.find("Fix search")
        )
        self.assertLess(
            printed_output.find("Fix search"),
            printed_output.find("Fix login")
        )
