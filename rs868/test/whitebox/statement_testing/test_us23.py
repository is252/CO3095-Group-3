
import unittest
import os
from unittest.mock import patch
from source import backlog


class TestUS23StatementTesting(unittest.TestCase):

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

    # US23: Test the empty story ID statement.
    def test_empty_story_id(self):
        with patch("builtins.input", return_value=""):
            with patch("builtins.print") as mock_print:
                backlog.add_acceptance_criteria()

        mock_print.assert_any_call("User story ID cannot be empty.")

    # US23: Test adding a valid criterion.
    def test_add_valid_criterion(self):
        with patch("builtins.input", side_effect=[
            "US01", "User can log in", "done"
        ]):
            with patch("builtins.print") as mock_print:
                backlog.add_acceptance_criteria()

        self.assertEqual(
            backlog.load_criteria()["US01"], ["User can log in"]
        )
        mock_print.assert_any_call(
            "\nAcceptance criteria saved successfully!"
        )

    # US23: Test the empty criterion statement.
    def test_empty_criterion(self):
        with patch("builtins.input", side_effect=[
            "US02", "", "User can create a task", "done"
        ]):
            with patch("builtins.print") as mock_print:
                backlog.add_acceptance_criteria()

        mock_print.assert_any_call(
            "Acceptance criteria cannot be empty."
        )
        self.assertEqual(
            backlog.load_criteria()["US02"],
            ["User can create a task"]
        )

    # US23: Test adding a criterion to an existing story.
    def test_existing_story(self):
        backlog.save_criteria({"US03": ["Existing criterion"]})

        with patch("builtins.input", side_effect=[
            "US03", "New criterion", "done"
        ]):
            backlog.add_acceptance_criteria()

        self.assertEqual(
            backlog.load_criteria()["US03"],
            ["Existing criterion", "New criterion"]
        )

    # US23: Test viewing a story with no criteria.
    def test_view_missing_criteria(self):
        backlog.save_criteria({})

        with patch("builtins.input", return_value="US99"):
            with patch("builtins.print") as mock_print:
                backlog.view_acceptance_criteria()

        mock_print.assert_any_call(
            "\nNo acceptance criteria found for this user story."
        )

    # US23: Test viewing existing criteria.
    def test_view_existing_criteria(self):
        backlog.save_criteria({
            "US01": ["User can log in", "User can log out"]
        })

        with patch("builtins.input", return_value="US01"):
            with patch("builtins.print") as mock_print:
                backlog.view_acceptance_criteria()

        output = str(mock_print.call_args_list)
        self.assertIn("User can log in", output)
        self.assertIn("User can log out", output)
