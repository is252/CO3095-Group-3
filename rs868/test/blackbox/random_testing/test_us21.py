
import unittest
from unittest.mock import patch
import json
import os
import random

from source.backlog import add_backlog_item


class TestUS21RandomTesting(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_backlog.json"
        random.seed(42)

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_random_backlog_inputs(self):

        item_types = ["1", "2", "3", "0", "invalid"]
        titles = [
            "Calendar feature",
            "Login bug",
            "",
            "   ",
            "Random title"
        ]
        descriptions = [
            "Allow users to view deadlines",
            "Login button does not work",
            "",
            "   ",
            "Random description"
        ]

        for i in range(30):

            if os.path.exists(self.test_file):
                os.remove(self.test_file)

            item_type = random.choice(item_types)
            title = random.choice(titles)
            description = random.choice(descriptions)

            expected_success = (
                item_type in ["1", "2"]
                and title.strip() != ""
                and description.strip() != ""
            )

            with self.subTest(
                item_type=item_type,
                title=title,
                description=description
            ):
                with patch("source.backlog.BACKLOG_FILE", self.test_file):
                    with patch(
                        "builtins.input",
                        side_effect=[item_type, title, description]
                    ):
                        add_backlog_item()

                if expected_success:
                    self.assertTrue(os.path.exists(self.test_file))

                    with open(self.test_file, "r") as file:
                        backlog = json.load(file)

                    self.assertEqual(len(backlog), 1)

                else:
                    self.assertFalse(os.path.exists(self.test_file))


if __name__ == "__main__":
    unittest.main()
