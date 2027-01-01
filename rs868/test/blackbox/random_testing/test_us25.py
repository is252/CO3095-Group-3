import unittest
import os
import random

import source.test_result as result_module
from source.test_result import TestResult


class TestUS25RandomTesting(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_test_results.json"
        result_module.TEST_RESULT_FILE = self.test_file
        self.result_manager = TestResult()

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_random_valid_task_ids(self):
        for _ in range(20):
            task_id = random.randint(1, 1000)

            result = self.result_manager.record_result(
                task_id, "TC001", "Passed"
            )

            self.assertEqual(result["task_id"], task_id)

    def test_random_test_identifiers(self):
        for number in range(1, 21):
            test_id = f"TC{random.randint(100, 999)}-{number}"

            result = self.result_manager.record_result(
                1, test_id, "Passed"
            )

            self.assertEqual(result["test_id"], test_id)

    def test_random_valid_outcomes(self):
        outcomes = ["Passed", "Failed", "Skipped"]

        for _ in range(20):
            outcome = random.choice(outcomes)

            result = self.result_manager.record_result(
                1, "TC001", outcome
            )

            self.assertEqual(result["outcome"], outcome)

    def test_random_result_retrieval(self):
        recorded = []

        for number in range(1, 11):
            result = self.result_manager.record_result(
                number, f"TC{number:03d}", "Passed"
            )
            recorded.append(result)

        for result in recorded:
            retrieved = self.result_manager.get_result(
                result["result_id"]
            )

            self.assertEqual(retrieved, result)

    def test_random_result_updates(self):
        for number in range(1, 11):
            result = self.result_manager.record_result(
                number, f"TC{number:03d}", "Passed"
            )

            updated = self.result_manager.update_result(
                result["result_id"],
                number,
                f"UPDATED-{number}",
                "Failed"
            )

            self.assertEqual(updated["outcome"], "Failed")
            self.assertEqual(
                updated["test_id"], f"UPDATED-{number}"
            )

    def test_random_invalid_outcomes(self):
        invalid_outcomes = [
            "Pending", "Unknown", "", None, 123, True
        ]

        for outcome in invalid_outcomes:
            with self.assertRaises(ValueError):
                self.result_manager.record_result(
                    1, "TC001", outcome
                )


if __name__ == "__main__":
    unittest.main()