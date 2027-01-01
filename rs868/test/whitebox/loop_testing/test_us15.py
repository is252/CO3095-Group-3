import unittest
import os

import source.budget as budget_module
from source.budget import Budget


class TestUS15LoopTesting(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_budgets.json"
        budget_module.BUDGET_FILE = self.test_file
        self.budget_manager = Budget()

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_loop_with_empty_budget_list(self):
        with self.assertRaises(ValueError):
            self.budget_manager.get_budget(1)

    def test_loop_with_one_budget(self):
        self.budget_manager.set_budget(1, 1000)

        result = self.budget_manager.get_budget(1)

        self.assertEqual(result["project_id"], 1)

    def test_loop_with_multiple_budgets(self):
        for project_id in range(1, 6):
            self.budget_manager.set_budget(project_id, 1000)

        result = self.budget_manager.get_budget(5)

        self.assertEqual(result["project_id"], 5)

    def test_loop_finds_first_budget(self):
        self.budget_manager.set_budget(1, 1000)
        self.budget_manager.set_budget(2, 2000)

        result = self.budget_manager.get_budget(1)

        self.assertEqual(result["allocated_budget"], 1000)

    def test_loop_finds_last_budget(self):
        self.budget_manager.set_budget(1, 1000)
        self.budget_manager.set_budget(2, 2000)
        self.budget_manager.set_budget(3, 3000)

        result = self.budget_manager.get_budget(3)

        self.assertEqual(result["allocated_budget"], 3000)

    def test_loop_updates_existing_budget(self):
        self.budget_manager.set_budget(1, 1000)
        self.budget_manager.set_budget(2, 2000)

        result = self.budget_manager.set_budget(2, 5000)

        self.assertEqual(result["allocated_budget"], 5000)
        self.assertEqual(len(self.budget_manager.budgets), 2)

    def test_loop_returns_error_when_project_not_found(self):
        self.budget_manager.set_budget(1, 1000)

        with self.assertRaises(ValueError):
            self.budget_manager.get_budget(99)

    def test_loop_gets_remaining_budget(self):
        self.budget_manager.set_budget(1, 1000)
        self.budget_manager.set_budget(2, 2000)
        self.budget_manager.set_expenditure(2, 500)

        self.assertEqual(
            self.budget_manager.get_remaining_budget(2), 1500
        )


if __name__ == "__main__":
    unittest.main()