
import unittest
import os
from unittest.mock import patch
from source import backlog


class TestUS23CategoryPartition(unittest.TestCase):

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

    # US23: Valid user story ID category.
    def test_valid_story_id(self):
        with patch("builtins.input", side_effect=["US01", "User can log in", "done"]):
            backlog.add_acceptance_criteria()

        self.assertEqual(
            backlog.load_criteria()["US01"], ["User can log in"]
        )

    # US23: Empty user story ID category.
    def test_empty_story_id(self):
        with patch("builtins.input", return_value=""):
            with patch("builtins.print") as mock_print:
                backlog.add_acceptance_criteria()

        mock_print.assert_any_call("User story ID cannot be empty.")

    # US23: Lowercase user story ID category.
    def test_lowercase_story_id(self):
        with patch("builtins.input", side_effect=["us02", "User can edit", "done"]):
            backlog.add_acceptance_criteria()

        self.assertIn("US02", backlog.load_criteria())

    # US23: Valid acceptance criterion category.
    def test_valid_criterion(self):
        with patch("builtins.input", side_effect=["US03", "User can delete", "done"]):
            backlog.add_acceptance_criteria()

        self.assertEqual(
            backlog.load_criteria()["US03"], ["User can delete"]
        )

    # US23: Empty acceptance criterion category.
    def test_empty_criterion(self):
        with patch("builtins.input", side_effect=["US04", "", "done"]):
            with patch("builtins.print") as mock_print:
                backlog.add_acceptance_criteria()

        mock_print.assert_any_call("Acceptance criteria cannot be empty.")

    # US23: Finish entering criteria category.
    def test_done_input(self):
        with patch("builtins.input", side_effect=["US05", "done"]):
            backlog.add_acceptance_criteria()

        self.assertEqual(backlog.load_criteria()["US05"], [])

    # US23: Existing user story criteria category.
    def test_existing_story_criteria(self):
        backlog.save_criteria({"US06": ["Existing criterion"]})

        with patch("builtins.input", side_effect=["US06", "New criterion", "done"]):
            backlog.add_acceptance_criteria()

        self.assertEqual(
            backlog.load_criteria()["US06"],
            ["Existing criterion", "New criterion"]
        )
