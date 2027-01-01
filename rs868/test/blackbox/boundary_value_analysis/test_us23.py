
import unittest
import os
from unittest.mock import patch
from source import backlog


class TestUS23BoundaryValueAnalysis(unittest.TestCase):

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

    # US23: Test the minimum valid user story ID.
    def test_minimum_story_id(self):
        with patch("builtins.input", side_effect=["US01", "First criterion", "done"]):
            backlog.add_acceptance_criteria()

        self.assertEqual(
            backlog.load_criteria()["US01"], ["First criterion"]
        )

    # US23: Test the maximum expected criterion length.
    def test_long_criterion(self):
        long_criterion = "A" * 1000

        with patch("builtins.input", side_effect=["US02", long_criterion, "done"]):
            backlog.add_acceptance_criteria()

        self.assertEqual(
            backlog.load_criteria()["US02"], [long_criterion]
        )

    # US23: Test an empty criterion at the lower boundary.
    def test_empty_criterion_boundary(self):
        with patch("builtins.input", side_effect=["US03", "", "done"]):
            with patch("builtins.print") as mock_print:
                backlog.add_acceptance_criteria()

        mock_print.assert_any_call("Acceptance criteria cannot be empty.")
        self.assertEqual(backlog.load_criteria()["US03"], [])

    # US23: Test whitespace-only criterion input.
    def test_whitespace_criterion_boundary(self):
        with patch("builtins.input", side_effect=["US04", "   ", "done"]):
            with patch("builtins.print") as mock_print:
                backlog.add_acceptance_criteria()

        mock_print.assert_any_call("Acceptance criteria cannot be empty.")
        self.assertEqual(backlog.load_criteria()["US04"], [])

    # US23: Test finishing immediately without adding criteria.
    def test_zero_criteria(self):
        with patch("builtins.input", side_effect=["US05", "done"]):
            backlog.add_acceptance_criteria()

        self.assertEqual(backlog.load_criteria()["US05"], [])

    # US23: Test viewing a story with one criterion.
    def test_one_criterion(self):
        backlog.save_criteria({"US06": ["User can log in"]})

        with patch("builtins.input", return_value="US06"):
            with patch("builtins.print") as mock_print:
                backlog.view_acceptance_criteria()

        self.assertIn("User can log in", str(mock_print.call_args_list))
