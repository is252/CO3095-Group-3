import unittest
import os

import source.test_result as result_module
from source.test_result import TestResult


class TestUS25ConditionTesting(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_test_results.json"
        result_module.TEST_RESULT_FILE = self.test_file
        self.result_manager = TestResult()

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_task_id_conditions(self):
        # Valid task ID
        result = self.result_manager.record_result(1, "TC001", "Passed")
        self.assertEqual(result["task_id"], 1)

        # Zero task ID
        with self.assertRaises(ValueError):
            self.result_manager.record_result(0, "TC002", "Passed")

        # Negative task ID
        with self.assertRaises(ValueError):
            self.result_manager.record_result(-1, "TC003", "Passed")

        # Non-integer task ID
        with self.assertRaises(ValueError):
            self.result_manager.record_result("one", "TC004", "Passed")

    def test_test_id_conditions(self):
        # Valid test identifier
        result = self.result_manager.record_result(1, "TC005", "Passed")
        self.assertEqual(result["test_id"], "TC005")

        # Empty test identifier
        with self.assertRaises(ValueError):
            self.result_manager.record_result(1, "", "Passed")

        # Whitespace-only test identifier
        with self.assertRaises(ValueError):
            self.result_manager.record_result(1, "   ", "Passed")

        # Non-string test identifier
        with self.assertRaises(ValueError):
            self.result_manager.record_result(1, 123, "Passed")

    def test_outcome_conditions(self):
        # Valid outcomes
        for outcome in ["Passed", "Failed", "Skipped"]:
            result = self.result_manager.record_result(1, "TC006", outcome)
            self.assertEqual(result["outcome"], outcome)

        # Invalid outcomes
        for outcome in ["Pending", "", None, 123, True]:
            with self.assertRaises(ValueError):
                self.result_manager.record_result(1, "TC007", outcome)

    def test_result_id_conditions(self):
        recorded = self.result_manager.record_result(1, "TC008", "Passed")

        # Valid result ID
        retrieved = self.result_manager.get_result(recorded["result_id"])
        self.assertEqual(retrieved, recorded)

        # Invalid result IDs
        for result_id in [0, -1, "one", None, True]:
            with self.assertRaises(ValueError):
                self.result_manager.get_result(result_id)


if __name__ == "__main__":
    unittest.main()