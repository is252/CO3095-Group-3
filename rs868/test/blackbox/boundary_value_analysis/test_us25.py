import unittest
import os

import source.test_result as result_module
from source.test_result import TestResult


class TestUS25BoundaryValueAnalysis(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_test_results.json"
        result_module.TEST_RESULT_FILE = self.test_file
        self.result_manager = TestResult()

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_minimum_valid_task_id(self):
        result = self.result_manager.record_result(
            1, "TC001", "Passed"
        )
        self.assertEqual(result["task_id"], 1)

    def test_zero_task_id_rejected(self):
        with self.assertRaises(ValueError):
            self.result_manager.record_result(
                0, "TC001", "Passed"
            )

    def test_negative_task_id_rejected(self):
        with self.assertRaises(ValueError):
            self.result_manager.record_result(
                -1, "TC001", "Passed"
            )

    def test_minimum_result_id(self):
        result = self.result_manager.record_result(
            1, "TC001", "Passed"
        )
        self.assertEqual(result["result_id"], 1)

    def test_empty_test_identifier_rejected(self):
        with self.assertRaises(ValueError):
            self.result_manager.record_result(
                1, "", "Passed"
            )

    def test_whitespace_test_identifier_rejected(self):
        with self.assertRaises(ValueError):
            self.result_manager.record_result(
                1, "   ", "Passed"
            )

    def test_single_character_test_identifier(self):
        result = self.result_manager.record_result(
            1, "A", "Passed"
        )
        self.assertEqual(result["test_id"], "A")

    def test_outcome_whitespace_normalised(self):
        result = self.result_manager.record_result(
            1, "TC001", "  passed  "
        )
        self.assertEqual(result["outcome"], "Passed")

    def test_invalid_outcome_rejected(self):
        with self.assertRaises(ValueError):
            self.result_manager.record_result(
                1, "TC001", "Pending"
            )

    def test_update_invalid_result_id(self):
        with self.assertRaises(ValueError):
            self.result_manager.update_result(
                0, 1, "TC001", "Passed"
            )


if __name__ == "__main__":
    unittest.main()