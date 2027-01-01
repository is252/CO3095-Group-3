import unittest
import os

import source.test_result as result_module
from source.test_result import TestResult


class TestUS25LoopTesting(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_test_results.json"
        result_module.TEST_RESULT_FILE = self.test_file
        self.result_manager = TestResult()

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_retrieve_multiple_results_loop(self):
        recorded_results = []

        for number in range(1, 6):
            result = self.result_manager.record_result(
                number, f"TC{number:03d}", "Passed"
            )
            recorded_results.append(result)

        for result in recorded_results:
            retrieved = self.result_manager.get_result(result["result_id"])
            self.assertEqual(retrieved, result)

    def test_update_multiple_results_loop(self):
        for number in range(1, 6):
            result = self.result_manager.record_result(
                number, f"TC{number:03d}", "Passed"
            )

            updated = self.result_manager.update_result(
                result["result_id"],
                number,
                f"UPDATED-{number}",
                "Failed"
            )

            self.assertEqual(updated["test_id"], f"UPDATED-{number}")
            self.assertEqual(updated["outcome"], "Failed")

    def test_invalid_outcomes_loop(self):
        invalid_outcomes = ["Pending", "Unknown", "", None, 123, True]

        for outcome in invalid_outcomes:
            with self.assertRaises(ValueError):
                self.result_manager.record_result(1, "TC001", outcome)

    def test_result_not_found_loop(self):
        invalid_ids = [0, -1, 999, "invalid", None]

        for result_id in invalid_ids:
            with self.assertRaises(ValueError):
                self.result_manager.get_result(result_id)


if __name__ == "__main__":
    unittest.main()