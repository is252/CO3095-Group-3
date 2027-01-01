
import unittest
import os
import random
from unittest.mock import patch
from source import backlog


class TestUS23RandomTesting(unittest.TestCase):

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


    def test_random_acceptance_criteria(self):
        random.seed(42)

        story_ids = ["US01", "US02", "us03", "", "   "]
        criteria_values = [
            "User can log in",
            "User can create a task",
            "",
            "   ",
            "done"
        ]

        for _ in range(30):
            story_id = random.choice(story_ids)
            criterion = random.choice(criteria_values)

            # Reset test data before each random combination.
            backlog.save_criteria({})

            with self.subTest(story_id=story_id, criterion=criterion):
                if not story_id.strip():
                    with patch("builtins.input", return_value=story_id):
                        with patch("builtins.print"):
                            backlog.add_acceptance_criteria()

                    self.assertEqual(backlog.load_criteria(), {})

                else:
                    with patch("builtins.input", side_effect=[
                        story_id, criterion, "done"
                    ]):
                        with patch("builtins.print"):
                            backlog.add_acceptance_criteria()

                    saved = backlog.load_criteria()
                    normalised_id = story_id.strip().upper()

                    if criterion.strip() and criterion.lower() != "done":
                        self.assertIn(
                            criterion.strip(), saved[normalised_id]
                        )
                    else:
                        self.assertEqual(saved[normalised_id], [])
