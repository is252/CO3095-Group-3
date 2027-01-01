import unittest
import os

import source.budget as budget_module
from source.budget import Budget


class TestUS15BranchTesting(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_budgets.json"
        budget_module.BUDGET_FILE = self.test_file
        self.budget_manager = Budget()

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_new_project_budget_branch(self):
        result = self.budget_manager.set_budget(1, 5000)

        self.assertEqual(result["allocated_budget"], 5000)

    def test_existing_project_budget_branch(self):
        self.budget_manager.set_budget(1, 5000)
        result = self.budget_manager.set_budget(1, 7000)

        self.assertEqual(result["allocated_budget"], 7000)
        self.assertEqual(len(self.budget_manager.budgets), 1)

    def test_missing_budget_file_branch(self):
        self.assertEqual(self.budget_manager.budgets, [])

    def test_existing_budget_file_branch(self):
        self.budget_manager.set_budget(1, 5000)

        new_manager = Budget()

        self.assertEqual(len(new_manager.budgets), 1)
        self.assertEqual(
            new_manager.budgets[0]["allocated_budget"], 5000
        )

    def test_expenditure_budget_found_branch(self):
        self.budget_manager.set_budget(1, 5000)
        result = self.budget_manager.set_expenditure(1, 2000)

        self.assertEqual(result["expenditure"], 2000)

    def test_expenditure_budget_not_found_branch(self):
        with self.assertRaises(ValueError):
            self.budget_manager.set_expenditure(1, 2000)

    def test_budget_overrun_true_branch(self):
        self.budget_manager.set_budget(1, 5000)
        self.budget_manager.set_expenditure(1, 6000)

        self.assertTrue(self.budget_manager.is_over_budget(1))

    def test_budget_overrun_false_branch(self):
        self.budget_manager.set_budget(1, 5000)
        self.budget_manager.set_expenditure(1, 2000)

        self.assertFalse(self.budget_manager.is_over_budget(1))


if __name__ == "__main__":
    unittest.main()