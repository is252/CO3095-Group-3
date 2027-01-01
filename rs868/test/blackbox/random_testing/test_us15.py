import unittest
import os
import random

import source.budget as budget_module
from source.budget import Budget


class TestUS15RandomTesting(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_budgets.json"
        budget_module.BUDGET_FILE = self.test_file
        self.budget_manager = Budget()

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_random_valid_budgets(self):
        for project_id in range(1, 21):
            amount = round(random.uniform(0, 100000), 2)
            budget = self.budget_manager.set_budget(project_id, amount)

            self.assertEqual(budget["allocated_budget"], amount)

    def test_random_valid_expenditure(self):
        for project_id in range(1, 11):
            allocated = round(random.uniform(100, 100000), 2)
            expenditure = round(random.uniform(0, allocated), 2)

            self.budget_manager.set_budget(project_id, allocated)
            budget = self.budget_manager.set_expenditure(
                project_id, expenditure
            )

            self.assertEqual(budget["expenditure"], expenditure)

    def test_random_budget_updates(self):
        for project_id in range(1, 11):
            first_amount = round(random.uniform(100, 5000), 2)
            second_amount = round(random.uniform(100, 5000), 2)

            self.budget_manager.set_budget(project_id, first_amount)
            updated = self.budget_manager.set_budget(
                project_id, second_amount
            )

            self.assertEqual(updated["allocated_budget"], second_amount)
            self.assertEqual(len(self.budget_manager.budgets), project_id)

    def test_random_remaining_budget(self):
        for project_id in range(1, 11):
            allocated = round(random.uniform(100, 10000), 2)
            expenditure = round(random.uniform(0, allocated), 2)

            self.budget_manager.set_budget(project_id, allocated)
            self.budget_manager.set_expenditure(
                project_id, expenditure
            )

            expected = round(allocated - expenditure, 2)

            self.assertEqual(
                self.budget_manager.get_remaining_budget(project_id),
                expected
            )

    def test_random_over_budget_detection(self):
        for project_id in range(1, 11):
            allocated = round(random.uniform(100, 10000), 2)
            expenditure = allocated + round(random.uniform(1, 500), 2)

            self.budget_manager.set_budget(project_id, allocated)
            self.budget_manager.set_expenditure(
                project_id, expenditure
            )

            self.assertTrue(
                self.budget_manager.is_over_budget(project_id)
            )

    def test_random_invalid_budgets(self):
        invalid_amounts = [-1, -100, "invalid", None, True, float("inf")]

        for amount in invalid_amounts:
            with self.assertRaises(ValueError):
                self.budget_manager.set_budget(1, amount)


if __name__ == "__main__":
    unittest.main()
