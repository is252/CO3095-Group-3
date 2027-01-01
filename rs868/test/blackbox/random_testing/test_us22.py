
import unittest
import os
import random
from unittest.mock import patch
from source import backlog


class TestUS22RandomTesting(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_backlog.json"
        self.patcher = patch.object(backlog, "BACKLOG_FILE", self.test_file)
        self.patcher.start()

        if os.path.exists(self.test_file):
            os.remove(self.test_file)

        backlog.save_backlog([
            {"id": 1, "type": "Feature Request", "title": "Add calendar",
             "description": "Create a calendar feature"},
            {"id": 2, "type": "Bug", "title": "Fix login",
             "description": "Fix the login issue"}
        ])

    def tearDown(self):
        self.patcher.stop()
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    # US22: Randomly test valid and invalid item IDs and priorities.
    def test_random_priorities(self):
        random.seed(42)

        item_ids = ["1", "2", "99", "abc", "0"]
        priorities = ["1", "2", "3", "4", "abc"]

        for _ in range(30):
            item_id = random.choice(item_ids)
            priority = random.choice(priorities)

            with self.subTest(item_id=item_id, priority=priority):
                backlog.save_backlog([
                    {"id": 1, "type": "Feature Request", "title": "Add calendar",
                     "description": "Create a calendar feature"},
                    {"id": 2, "type": "Bug", "title": "Fix login",
                     "description": "Fix the login issue"}
                ])

                with patch("builtins.input", side_effect=[item_id, priority]):
                    backlog.set_priority()

                items = backlog.load_backlog()

                if item_id in ["1", "2"] and priority in ["1", "2", "3"]:
                    selected_item = next(
                        item for item in items if item["id"] == int(item_id)
                    )
                    self.assertEqual(selected_item["priority"], int(priority))
                else:
                    for item in items:
                        self.assertNotIn("priority", item)
