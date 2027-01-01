import unittest
import os

import source.test_result as result_module
from source.test_result import TestResult


class TestUS25CategoryPartition(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_test_results.json"
        result_module.TEST_RESULT_FILE = self.test_file
        self.result_manager = TestResult()

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    # Valid outcome categories
    def test_passed_outcome(self):
        result = self.result_manager.record_result(
            1, "TC001", "Passed"
        )
        self.assertEqual(result["outcome"], "Passed")

    def test_failed_outcome(self):
        result = self.result_manager.record_result(
            1, "TC002", "Failed"
        )
        self.assertEqual(result["outcome"], "Failed")

    def test_skipped_outcome(self):
        result = self.result_manager.record_result(
            1, "TC003", "Skipped"
        )
        self.assertEqual(result["outcome"], "Skipped")

    # Invalid outcome categories
    def test_pending_outcome(self):
        with self.assertRaises(ValueError):
            self.result_manager.record_result(
                1, "TC004", "Pending"
            )

    def test_numeric_outcome(self):
        with self.assertRaises(ValueError):
            self.result_manager.record_result(
                1, "TC005", 123
            )

    def test_none_outcome(self):
        with self.assertRaises(ValueError):
            self.result_manager.record_result(
                1, "TC006", None
            )

    # Test identifier categories
    def test_valid_test_identifier(self):
        result = self.result_manager.record_result(
            1, "TEST-001", "Passed"
        )
        self.assertEqual(result["test_id"], "TEST-001")

    def test_numeric_test_identifier(self):
        with self.assertRaises(ValueError):
            self.result_manager.record_result(
                1, 123, "Passed"
            )

    def test_none_test_identifier(self):
        with self.assertRaises(ValueError):
            self.result_manager.record_result(
                1, None, "Passed"
            )

    # Task ID categories
    def test_boolean_task_id(self):
        with self.assertRaises(ValueError):
            self.result_manager.record_result(
                True, "TC007", "Passed"
            )


if __name__ == "__main__":
    unittest.main()