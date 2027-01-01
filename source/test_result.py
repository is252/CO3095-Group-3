import json
import os


TEST_RESULT_FILE = "test_results.json"


class TestResult:

    __test__ = False

    # US25 - Initialise test result storage
    def __init__(self):
        self.test_results = self.load_test_results()

    # US25 - Load existing test results
    def load_test_results(self):
        if not os.path.exists(TEST_RESULT_FILE):
            return []

        try:
            with open(TEST_RESULT_FILE, "r", encoding="utf-8") as file:
                results = json.load(file)

            if not isinstance(results, list):
                raise ValueError("Invalid test result data.")

            return results

        except (json.JSONDecodeError, OSError):
            raise ValueError("Unable to load test results.")

    # US25 - Save test results
    def save_test_results(self):
        with open(TEST_RESULT_FILE, "w", encoding="utf-8") as file:
            json.dump(self.test_results, file, indent=4)


    # US25 - Record a test result against a task
    def record_result(self, task_id, test_id, outcome):

        if type(task_id) is not int or task_id <= 0:
            raise ValueError("Invalid task ID.")

        if not isinstance(test_id, str) or not test_id.strip():
            raise ValueError("Test identifier cannot be empty.")

        if not isinstance(outcome, str):
            raise ValueError("Invalid test outcome.")

        outcome = outcome.strip().capitalize()

        if outcome not in ["Passed", "Failed", "Skipped"]:
            raise ValueError(
                "Outcome must be Passed, Failed or Skipped."
            )

        result_id = max(
            (result["result_id"] for result in self.test_results),
            default=0
        ) + 1

        new_result = {
            "result_id": result_id,
            "task_id": task_id,
            "test_id": test_id.strip(),
            "outcome": outcome
        }

        self.test_results.append(new_result)
        self.save_test_results()

        return new_result


    # US25 - Retrieve a test result by ID
    def get_result(self, result_id):

        if type(result_id) is not int or result_id <= 0:
            raise ValueError("Invalid result ID.")

        for result in self.test_results:
            if result["result_id"] == result_id:
                return result.copy()

        raise ValueError("Test result not found.")

    # US25 - Retrieve all test results
    def get_all_results(self):
        return self.test_results.copy()

    # US25 - Update an existing test result
    def update_result(self, result_id, task_id, test_id, outcome):

        if type(result_id) is not int or result_id <= 0:
            raise ValueError("Invalid result ID.")

        if type(task_id) is not int or task_id <= 0:
            raise ValueError("Invalid task ID.")

        if not isinstance(test_id, str) or not test_id.strip():
            raise ValueError("Test identifier cannot be empty.")

        if not isinstance(outcome, str):
            raise ValueError("Invalid test outcome.")

        outcome = outcome.strip().capitalize()

        if outcome not in ["Passed", "Failed", "Skipped"]:
            raise ValueError(
                "Outcome must be Passed, Failed or Skipped."
            )

        for result in self.test_results:
            if result["result_id"] == result_id:

                result["task_id"] = task_id
                result["test_id"] = test_id.strip()
                result["outcome"] = outcome

                self.save_test_results()

                return result.copy()

        raise ValueError("Test result not found.")