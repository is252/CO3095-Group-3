import unittest
import os

import source.budget as budget_module
from source.budget import Budget


class TestUS15EquivalencePartitioning(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_budgets.json"
        budget_module.BUDGET_FILE = self.test_file
        self.budget_manager = Budget()

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_valid_integer_budget(self):
        budget = self.budget_manager.set_budget(1, 5000)
        self.assertEqual(budget["allocated_budget"], 5000)

    def test_valid_decimal_budget(self):
        budget = self.budget_manager.set_budget(1, 2500.50)
        self.assertEqual(budget["allocated_budget"], 2500.50)

    def test_zero_budget(self):
        budget = self.budget_manager.set_budget(1, 0)
        self.assertEqual(budget["allocated_budget"], 0)

    def test_negative_budget(self):
        with self.assertRaises(ValueError):
            self.budget_manager.set_budget(1, -100)

    def test_invalid_budget_type(self):
        with self.assertRaises(ValueError):
            self.budget_manager.set_budget(1, "5000")

    def test_valid_expenditure(self):
        self.budget_manager.set_budget(1, 5000)
        budget = self.budget_manager.set_expenditure(1, 2000)
        self.assertEqual(budget["expenditure"], 2000)

    def test_negative_expenditure(self):
        self.budget_manager.set_budget(1, 5000)

        with self.assertRaises(ValueError):
            self.budget_manager.set_expenditure(1, -200)

    def test_expenditure_without_budget(self):
        with self.assertRaises(ValueError):
            self.budget_manager.set_expenditure(1, 2000)


if __name__ == "__main__":
    unittest.main()