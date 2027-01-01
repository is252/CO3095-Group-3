import unittest
import os

import source.budget as budget_module
from source.budget import Budget


class TestUS15BoundaryValueAnalysis(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_budgets.json"
        budget_module.BUDGET_FILE = self.test_file
        self.budget_manager = Budget()

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_zero_budget(self):
        budget = self.budget_manager.set_budget(1, 0)
        self.assertEqual(budget["allocated_budget"], 0)

    def test_smallest_positive_budget(self):
        budget = self.budget_manager.set_budget(1, 0.01)
        self.assertEqual(budget["allocated_budget"], 0.01)

    def test_budget_rounds_to_two_decimal_places(self):
        budget = self.budget_manager.set_budget(1, 10.567)
        self.assertEqual(budget["allocated_budget"], 10.57)

    def test_negative_budget_rejected(self):
        with self.assertRaises(ValueError):
            self.budget_manager.set_budget(1, -0.01)

    def test_zero_expenditure(self):
        self.budget_manager.set_budget(1, 100)
        budget = self.budget_manager.set_expenditure(1, 0)
        self.assertEqual(budget["expenditure"], 0)

    def test_small_positive_expenditure(self):
        self.budget_manager.set_budget(1, 100)
        budget = self.budget_manager.set_expenditure(1, 0.01)
        self.assertEqual(budget["expenditure"], 0.01)

    def test_negative_expenditure_rejected(self):
        self.budget_manager.set_budget(1, 100)

        with self.assertRaises(ValueError):
            self.budget_manager.set_expenditure(1, -0.01)

    def test_infinite_budget_rejected(self):
        with self.assertRaises(ValueError):
            self.budget_manager.set_budget(1, float("inf"))

    def test_nan_expenditure_rejected(self):
        self.budget_manager.set_budget(1, 100)

        with self.assertRaises(ValueError):
            self.budget_manager.set_expenditure(1, float("nan"))

    def test_zero_project_id_rejected(self):
        with self.assertRaises(ValueError):
            self.budget_manager.set_budget(0, 100)


if __name__ == "__main__":
    unittest.main()
