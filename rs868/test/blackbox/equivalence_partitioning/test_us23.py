
import unittest
import os
from unittest.mock import patch
from source import backlog


class TestUS23EquivalencePartitioning(unittest.TestCase):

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

    # US23: Test adding valid acceptance criteria.
    def test_add_valid_criteria(self):
        with patch("builtins.input", side_effect=[
            "US01", "User can log in", "done"
        ]):
            backlog.add_acceptance_criteria()

        criteria = backlog.load_criteria()
        self.assertEqual(criteria["US01"], ["User can log in"])

    # US23: Test an empty user story ID.
    def test_empty_story_id(self):
        with patch("builtins.input", return_value=""):
            with patch("builtins.print") as mock_print:
                backlog.add_acceptance_criteria()

        mock_print.assert_any_call("User story ID cannot be empty.")
        self.assertEqual(backlog.load_criteria(), {})

    # US23: Test adding multiple acceptance criteria.
    def test_multiple_criteria(self):
        with patch("builtins.input", side_effect=[
            "US02", "User can create a task",
            "User can edit a task", "done"
        ]):
            backlog.add_acceptance_criteria()

        criteria = backlog.load_criteria()
        self.assertEqual(len(criteria["US02"]), 2)

    # US23: Test that empty criteria are rejected.
    def test_empty_criterion(self):
        with patch("builtins.input", side_effect=[
            "US03", "", "User can delete a task", "done"
        ]):
            with patch("builtins.print") as mock_print:
                backlog.add_acceptance_criteria()

        criteria = backlog.load_criteria()
        self.assertEqual(criteria["US03"], ["User can delete a task"])
        mock_print.assert_any_call("Acceptance criteria cannot be empty.")

    # US23: Test viewing existing acceptance criteria.
    def test_view_existing_criteria(self):
        backlog.save_criteria({
            "US01": ["User can log in"]
        })

        with patch("builtins.input", return_value="US01"):
            with patch("builtins.print") as mock_print:
                backlog.view_acceptance_criteria()

        self.assertIn("User can log in", str(mock_print.call_args_list))

    # US23: Test viewing a user story with no criteria.
    def test_view_missing_criteria(self):
        backlog.save_criteria({})

        with patch("builtins.input", return_value="US99"):
            with patch("builtins.print") as mock_print:
                backlog.view_acceptance_criteria()

        mock_print.assert_any_call(
            "\nNo acceptance criteria found for this user story."
        )
