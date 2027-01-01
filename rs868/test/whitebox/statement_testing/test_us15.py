import unittest
import os

import source.budget as budget_module
from source.budget import Budget


class TestUS15StatementTesting(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_budgets.json"
        budget_module.BUDGET_FILE = self.test_file
        self.budget_manager = Budget()

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_budget_initialisation(self):
        self.assertEqual(self.budget_manager.budgets, [])

    def test_set_budget(self):
        result = self.budget_manager.set_budget(1, 5000)

        self.assertEqual(result["project_id"], 1)
        self.assertEqual(result["allocated_budget"], 5000)
        self.assertEqual(result["expenditure"], 0)

    def test_update_budget(self):
        self.budget_manager.set_budget(1, 5000)
        result = self.budget_manager.set_budget(1, 7000)

        self.assertEqual(result["allocated_budget"], 7000)
        self.assertEqual(len(self.budget_manager.budgets), 1)

    def test_set_expenditure(self):
        self.budget_manager.set_budget(1, 5000)
        result = self.budget_manager.set_expenditure(1, 2000)

        self.assertEqual(result["expenditure"], 2000)

    def test_remaining_budget(self):
        self.budget_manager.set_budget(1, 5000)
        self.budget_manager.set_expenditure(1, 2000)

        self.assertEqual(
            self.budget_manager.get_remaining_budget(1),
            3000
        )

    def test_over_budget_detection(self):
        self.budget_manager.set_budget(1, 5000)
        self.budget_manager.set_expenditure(1, 6000)

        self.assertTrue(self.budget_manager.is_over_budget(1))

    def test_get_budget(self):
        self.budget_manager.set_budget(1, 5000)
        result = self.budget_manager.get_budget(1)

        self.assertEqual(result["allocated_budget"], 5000)


if __name__ == "__main__":
    unittest.main()