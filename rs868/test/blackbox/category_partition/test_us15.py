import unittest
import os

import source.budget as budget_module
from source.budget import Budget


class TestUS15CategoryPartition(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_budgets.json"
        budget_module.BUDGET_FILE = self.test_file
        self.budget_manager = Budget()

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    # Valid budget categories
    def test_integer_budget(self):
        budget = self.budget_manager.set_budget(1, 5000)
        self.assertEqual(budget["allocated_budget"], 5000)

    def test_decimal_budget(self):
        budget = self.budget_manager.set_budget(1, 2500.75)
        self.assertEqual(budget["allocated_budget"], 2500.75)

    def test_zero_budget(self):
        budget = self.budget_manager.set_budget(1, 0)
        self.assertEqual(budget["allocated_budget"], 0)

    # Invalid budget categories
    def test_string_budget(self):
        with self.assertRaises(ValueError):
            self.budget_manager.set_budget(1, "5000")

    def test_boolean_budget(self):
        with self.assertRaises(ValueError):
            self.budget_manager.set_budget(1, True)

    def test_none_budget(self):
        with self.assertRaises(ValueError):
            self.budget_manager.set_budget(1, None)

    # Expenditure categories
    def test_valid_expenditure(self):
        self.budget_manager.set_budget(1, 5000)
        budget = self.budget_manager.set_expenditure(1, 1500)
        self.assertEqual(budget["expenditure"], 1500)

    def test_invalid_expenditure_type(self):
        self.budget_manager.set_budget(1, 5000)

        with self.assertRaises(ValueError):
            self.budget_manager.set_expenditure(1, "1500")

    def test_boolean_expenditure(self):
        self.budget_manager.set_budget(1, 5000)

        with self.assertRaises(ValueError):
            self.budget_manager.set_expenditure(1, False)


if __name__ == "__main__":
    unittest.main()