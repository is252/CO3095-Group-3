
import unittest
import os
from unittest.mock import patch
from source import backlog


class TestUS23LoopTesting(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_acceptance_criteria.json"
        self.patcher = patch.object(backlog, "CRITERIA_FILE", self.test_file)
        self.patcher.start()

        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def tearDown(self):
        self.patcher.stop()
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    # US23: Test the input loop with zero criteria.
    def test_loop_zero_criteria(self):
        with patch("builtins.input", side_effect=["US01", "done"]):
            backlog.add_acceptance_criteria()

        self.assertEqual(backlog.load_criteria()["US01"], [])

    # US23: Test the input loop with one criterion.
    def test_loop_one_criterion(self):
        with patch("builtins.input", side_effect=[
            "US02", "User can log in", "done"
        ]):
            backlog.add_acceptance_criteria()

        self.assertEqual(
            backlog.load_criteria()["US02"], ["User can log in"]
        )

    # US23: Test the input loop with multiple criteria.
    def test_loop_multiple_criteria(self):
        with patch("builtins.input", side_effect=[
            "US03",
            "User can log in",
            "User can log out",
            "User can reset password",
            "done"
        ]):
            backlog.add_acceptance_criteria()

        self.assertEqual(
            backlog.load_criteria()["US03"],
            [
                "User can log in",
                "User can log out",
                "User can reset password"
            ]
        )

    # US23: Test the input loop continues after an empty criterion.
    def test_loop_with_empty_criterion(self):
        with patch("builtins.input", side_effect=[
            "US04", "", "User can create a task", "done"
        ]):
            with patch("builtins.print") as mock_print:
                backlog.add_acceptance_criteria()

        self.assertEqual(
            backlog.load_criteria()["US04"],
            ["User can create a task"]
        )
        mock_print.assert_any_call(
            "Acceptance criteria cannot be empty."
        )

    # US23: Test the viewing loop with multiple criteria.
    def test_view_multiple_criteria(self):
        backlog.save_criteria({
            "US05": [
                "User can create a task",
                "User can edit a task",
                "User can delete a task"
            ]
        })

        with patch("builtins.input", return_value="US05"):
            with patch("builtins.print") as mock_print:
                backlog.view_acceptance_criteria()

        output = str(mock_print.call_args_list)
        self.assertIn("1. User can create a task", output)
        self.assertIn("2. User can edit a task", output)
        self.assertIn("3. User can delete a task", output)
