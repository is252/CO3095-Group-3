
import unittest
import os
from unittest.mock import patch
from source import backlog


class TestUS23BranchTesting(unittest.TestCase):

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

    # US23: Test the empty story ID branch.
    def test_empty_story_id_branch(self):
        with patch("builtins.input", return_value=""):
            with patch("builtins.print") as mock_print:
                backlog.add_acceptance_criteria()

        mock_print.assert_any_call("User story ID cannot be empty.")

    # US23: Test the new story ID branch.
    def test_new_story_id_branch(self):
        with patch("builtins.input", side_effect=[
            "US01", "User can log in", "done"
        ]):
            backlog.add_acceptance_criteria()

        self.assertEqual(
            backlog.load_criteria()["US01"], ["User can log in"]
        )

    # US23: Test the existing story ID branch.
    def test_existing_story_id_branch(self):
        backlog.save_criteria({"US02": ["Existing criterion"]})

        with patch("builtins.input", side_effect=[
            "US02", "New criterion", "done"
        ]):
            backlog.add_acceptance_criteria()

        self.assertEqual(
            backlog.load_criteria()["US02"],
            ["Existing criterion", "New criterion"]
        )

    # US23: Test the done branch.
    def test_done_branch(self):
        with patch("builtins.input", side_effect=[
            "US03", "done"
        ]):
            backlog.add_acceptance_criteria()

        self.assertEqual(backlog.load_criteria()["US03"], [])

    # US23: Test the empty criterion branch.
    def test_empty_criterion_branch(self):
        with patch("builtins.input", side_effect=[
            "US04", "", "done"
        ]):
            with patch("builtins.print") as mock_print:
                backlog.add_acceptance_criteria()

        mock_print.assert_any_call(
            "Acceptance criteria cannot be empty."
        )

    # US23: Test the valid criterion branch.
    def test_valid_criterion_branch(self):
        with patch("builtins.input", side_effect=[
            "US05", "User can create a task", "done"
        ]):
            backlog.add_acceptance_criteria()

        self.assertEqual(
            backlog.load_criteria()["US05"],
            ["User can create a task"]
        )

    # US23: Test the missing criteria branch.
    def test_missing_criteria_branch(self):
        backlog.save_criteria({})

        with patch("builtins.input", return_value="US99"):
            with patch("builtins.print") as mock_print:
                backlog.view_acceptance_criteria()

        mock_print.assert_any_call(
            "\nNo acceptance criteria found for this user story."
        )

    # US23: Test the existing criteria branch.
    def test_existing_criteria_branch(self):
        backlog.save_criteria({
            "US06": ["User can log in"]
        })

        with patch("builtins.input", return_value="US06"):
            with patch("builtins.print") as mock_print:
                backlog.view_acceptance_criteria()

        self.assertIn(
            "User can log in", str(mock_print.call_args_list)
        )
