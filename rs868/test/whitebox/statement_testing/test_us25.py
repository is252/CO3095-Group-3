import unittest
import os

import source.test_result as result_module
from source.test_result import TestResult


class TestUS25StatementTesting(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_test_results.json"
        result_module.TEST_RESULT_FILE = self.test_file
        self.result_manager = TestResult()

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_record_result_statements(self):
        result = self.result_manager.record_result(1, "TC001", "Passed")

        self.assertEqual(result["result_id"], 1)
        self.assertEqual(result["task_id"], 1)
        self.assertEqual(result["test_id"], "TC001")
        self.assertEqual(result["outcome"], "Passed")

    def test_retrieve_result_statements(self):
        recorded = self.result_manager.record_result(1, "TC002", "Failed")

        retrieved = self.result_manager.get_result(recorded["result_id"])

        self.assertEqual(retrieved, recorded)

    def test_get_all_results_statements(self):
        self.result_manager.record_result(1, "TC003", "Passed")
        self.result_manager.record_result(2, "TC004", "Failed")

        results = self.result_manager.get_all_results()

        self.assertEqual(len(results), 2)

    def test_update_result_statements(self):
        recorded = self.result_manager.record_result(1, "TC005", "Passed")

        updated = self.result_manager.update_result(
            recorded["result_id"], 1, "TC005-UPDATED", "Failed"
        )

        self.assertEqual(updated["test_id"], "TC005-UPDATED")
        self.assertEqual(updated["outcome"], "Failed")

    def test_invalid_result_id_statement(self):
        with self.assertRaises(ValueError):
            self.result_manager.get_result(-1)


if __name__ == "__main__":
    unittest.main()