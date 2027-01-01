import unittest
import os

import source.budget as budget_module
from source.budget import Budget


class TestUS15ConditionTesting(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_budgets.json"
        budget_module.BUDGET_FILE = self.test_file
        self.budget_manager = Budget()

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    # Project ID validation conditions
    def test_project_id_zero(self):
        with self.assertRaises(ValueError):
            self.budget_manager.set_budget(0, 100)

    def test_project_id_boolean(self):
        with self.assertRaises(ValueError):
            self.budget_manager.set_budget(True, 100)

    # Budget amount validation conditions
    def test_negative_budget(self):
        with self.assertRaises(ValueError):
            self.budget_manager.set_budget(1, -100)

    def test_boolean_budget(self):
        with self.assertRaises(ValueError):
            self.budget_manager.set_budget(1, True)

    def test_invalid_budget_type(self):
        with self.assertRaises(ValueError):
            self.budget_manager.set_budget(1, "100")

    def test_infinite_budget(self):
        with self.assertRaises(ValueError):
            self.budget_manager.set_budget(1, float("inf"))

    # Expenditure validation conditions
    def test_negative_expenditure(self):
        self.budget_manager.set_budget(1, 1000)

        with self.assertRaises(ValueError):
            self.budget_manager.set_expenditure(1, -50)

    def test_nan_expenditure(self):
        self.budget_manager.set_budget(1, 1000)

        with self.assertRaises(ValueError):
            self.budget_manager.set_expenditure(1, float("nan"))

    # Remaining budget and overrun conditions
    def test_budget_remaining_positive(self):
        self.budget_manager.set_budget(1, 1000)
        self.budget_manager.set_expenditure(1, 400)

        self.assertEqual(
            self.budget_manager.get_remaining_budget(1), 600
        )

    def test_budget_remaining_zero(self):
        self.budget_manager.set_budget(1, 1000)
        self.budget_manager.set_expenditure(1, 1000)

        self.assertEqual(
            self.budget_manager.get_remaining_budget(1), 0
        )
        self.assertFalse(self.budget_manager.is_over_budget(1))

    def test_budget_overrun(self):
        self.budget_manager.set_budget(1, 1000)
        self.budget_manager.set_expenditure(1, 1200)

        self.assertTrue(self.budget_manager.is_over_budget(1))


if __name__ == "__main__":
    unittest.main()