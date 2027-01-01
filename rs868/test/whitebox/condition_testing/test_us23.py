
import unittest
import os
from unittest.mock import patch
from source import backlog


class TestUS23ConditionTesting(unittest.TestCase):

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

    # US23: Test empty story ID condition.
    def test_empty_story_id(self):
        with patch("builtins.input", return_value=""):
            with patch("builtins.print"):
                backlog.add_acceptance_criteria()

        self.assertEqual(backlog.load_criteria(), {})

    # US23: Test non-empty story ID condition.
    def test_non_empty_story_id(self):
        with patch("builtins.input", side_effect=[
            "US01", "User can log in", "done"
        ]):
            backlog.add_acceptance_criteria()

        self.assertEqual(
            backlog.load_criteria()["US01"], ["User can log in"]
        )

    # US23: Test criterion is empty.
    def test_empty_criterion(self):
        with patch("builtins.input", side_effect=[
            "US02", "", "done"
        ]):
            with patch("builtins.print") as mock_print:
                backlog.add_acceptance_criteria()

        mock_print.assert_any_call(
            "Acceptance criteria cannot be empty."
        )

    # US23: Test criterion is not empty.
    def test_non_empty_criterion(self):
        with patch("builtins.input", side_effect=[
            "US03", "User can create a task", "done"
        ]):
            backlog.add_acceptance_criteria()

        self.assertEqual(
            backlog.load_criteria()["US03"],
            ["User can create a task"]
        )

    # US23: Test done condition ends the input loop.
    def test_done_condition(self):
        with patch("builtins.input", side_effect=[
            "US04", "User can edit a task", "done"
        ]):
            backlog.add_acceptance_criteria()

        self.assertEqual(
            backlog.load_criteria()["US04"],
            ["User can edit a task"]
        )

    # US23: Test existing story condition when viewing criteria.
    def test_existing_criteria_condition(self):
        backlog.save_criteria({
            "US05": ["User can log in"]
        })

        with patch("builtins.input", return_value="US05"):
            with patch("builtins.print") as mock_print:
                backlog.view_acceptance_criteria()

        self.assertIn(
            "User can log in", str(mock_print.call_args_list)
        )

    # US23: Test missing story condition when viewing criteria.
    def test_missing_criteria_condition(self):
        backlog.save_criteria({})

        with patch("builtins.input", return_value="US99"):
            with patch("builtins.print") as mock_print:
                backlog.view_acceptance_criteria()

        mock_print.assert_any_call(
            "\nNo acceptance criteria found for this user story."
        )
