import unittest
import os

import source.test_result as result_module
from source.test_result import TestResult


class TestUS25BranchTesting(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_test_results.json"
        result_module.TEST_RESULT_FILE = self.test_file
        self.result_manager = TestResult()

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_record_result_branches(self):
        # Valid task ID branch
        result = self.result_manager.record_result(1, "TC001", "Passed")
        self.assertEqual(result["outcome"], "Passed")

        # Invalid task ID branch
        with self.assertRaises(ValueError):
            self.result_manager.record_result(0, "TC002", "Passed")

        # Invalid test ID branch
        with self.assertRaises(ValueError):
            self.result_manager.record_result(1, "", "Passed")

        # Invalid outcome branch
        with self.assertRaises(ValueError):
            self.result_manager.record_result(1, "TC003", "Pending")

    def test_retrieve_result_branches(self):
        recorded = self.result_manager.record_result(1, "TC004", "Passed")

        # Result found branch
        retrieved = self.result_manager.get_result(recorded["result_id"])
        self.assertEqual(retrieved, recorded)

        # Result not found branch
        with self.assertRaises(ValueError):
            self.result_manager.get_result(999)

    def test_update_result_branches(self):
        recorded = self.result_manager.record_result(1, "TC005", "Passed")

        # Successful update branch
        updated = self.result_manager.update_result(
            recorded["result_id"], 1, "TC005-UPDATED", "Failed"
        )
        self.assertEqual(updated["outcome"], "Failed")

        # Invalid result ID branch
        with self.assertRaises(ValueError):
            self.result_manager.update_result(
                999, 1, "TC006", "Passed"
            )

        # Invalid outcome branch
        with self.assertRaises(ValueError):
            self.result_manager.update_result(
                recorded["result_id"], 1, "TC005", "Pending"
            )

    def test_get_all_results_branches(self):
        # Empty results branch
        self.assertEqual(self.result_manager.get_all_results(), [])

        # Results available branch
        self.result_manager.record_result(1, "TC007", "Passed")
        self.assertEqual(len(self.result_manager.get_all_results()), 1)


if __name__ == "__main__":
    unittest.main()