
import unittest
import os
from unittest.mock import patch
from source import backlog


class TestUS22BoundaryValueAnalysis(unittest.TestCase):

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

    # US22: Test priority at the lowest boundary.
    def test_lowest_priority(self):
        with patch("builtins.input", side_effect=["1", "1"]):
            backlog.set_priority()

        items = backlog.load_backlog()
        self.assertEqual(items[0]["priority"], 1)

    # US22: Test priority at the highest expected boundary.
    def test_highest_priority(self):
        with patch("builtins.input", side_effect=["1", "3"]):
            backlog.set_priority()

        items = backlog.load_backlog()
        self.assertEqual(items[0]["priority"], 3)

    # US22: Test priority below the lowest boundary.
    def test_priority_below_boundary(self):
        with patch("builtins.input", side_effect=["1", "0"]):
            backlog.set_priority()

        items = backlog.load_backlog()
        self.assertNotEqual(items[0].get("priority"), 0)

    # US22: Test priority above the highest expected boundary.
    def test_priority_above_boundary(self):
        with patch("builtins.input", side_effect=["1", "6"]):
            backlog.set_priority()

        items = backlog.load_backlog()
        self.assertNotEqual(items[0].get("priority"), 6)
