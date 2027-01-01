import unittest
import os

import source.test_result as result_module
from source.test_result import TestResult


class TestUS25EquivalencePartitioning(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_test_results.json"
        result_module.TEST_RESULT_FILE = self.test_file
        self.result_manager = TestResult()

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_valid_passed_result(self):
        result = self.result_manager.record_result(
            1, "TC001", "Passed"
        )
        self.assertEqual(result["outcome"], "Passed")

    def test_valid_failed_result(self):
        result = self.result_manager.record_result(
            1, "TC002", "Failed"
        )
        self.assertEqual(result["outcome"], "Failed")

    def test_valid_skipped_result(self):
        result = self.result_manager.record_result(
            1, "TC003", "Skipped"
        )
        self.assertEqual(result["outcome"], "Skipped")

    def test_empty_test_identifier(self):
        with self.assertRaises(ValueError):
            self.result_manager.record_result(1, "", "Passed")

    def test_invalid_outcome(self):
        with self.assertRaises(ValueError):
            self.result_manager.record_result(
                1, "TC004", "Unknown"
            )

    def test_invalid_task_id(self):
        with self.assertRaises(ValueError):
            self.result_manager.record_result(
                -1, "TC005", "Passed"
            )

    def test_non_integer_task_id(self):
        with self.assertRaises(ValueError):
            self.result_manager.record_result(
                "one", "TC006", "Passed"
            )

    def test_valid_lowercase_outcome(self):
        result = self.result_manager.record_result(
            1, "TC007", "passed"
        )
        self.assertEqual(result["outcome"], "Passed")


if __name__ == "__main__":
    unittest.main()