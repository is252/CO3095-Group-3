import unittest
from datetime import date, timedelta
from source.task import Task

class TestUS12(unittest.TestCase):
    #lt-us12-01: testing 0 iterations
    def test0Iterations(self):
        task = Task(tasks = [])
        result = task.detect_overdue_tasks()
        self.assertEqual(result, [])

    #lt-us12-02: testing 1 iteration
    def test1Iteration(self):
        yesterday = (date.today() - timedelta(days = 1)).strftime("%d/%m/%Y")
        tasks = [{"task_id": 1, "deadline": yesterday, "status": "To Do"}]
        task = Task(tasks = tasks)
        result = task.detect_overdue_tasks()
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 1)

    #lt-us12-03: testing 2 iterations
    def test2Iterations(self):
        yesterday = (date.today() - timedelta(days = 1)).strftime("%d/%m/%Y")
        tomorrow = (date.today() + timedelta(days=1)).strftime("%d/%m/%Y")
        tasks = [{"task_id": 1, "deadline": yesterday, "status": "To Do"}, {"task_id": 2, "deadline": tomorrow, "status": "To Do"}]
        task = Task(tasks = tasks)
        result = task.detect_overdue_tasks()
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 1)

    #lt-us12-04: testing 5 iterations
    def test5Iterations(self):
        yesterday = (date.today() - timedelta(days = 1)).strftime("%d/%m/%Y")
        tomorrow = (date.today() + timedelta(days=1)).strftime("%d/%m/%Y")
        today = date.today().strftime("%d/%m/%Y")
        tasks = [{"task_id": 1, "deadline": yesterday, "status": "To Do"},
                 {"task_id": 2, "deadline": yesterday, "status": "Completed"},
                 {"task_id": 3, "deadline": tomorrow, "status": "To Do"},
                 {"task_id": 4, "deadline": yesterday, "status": "In Progress"},
                 {"task_id": 5, "deadline": today, "status": "To Do"},]
        task = Task(tasks = tasks)
        result = task.detect_overdue_tasks()
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["task_id"], 1)
        self.assertEqual(result[1]["task_id"], 4)

if __name__ == "__main__":
    unittest.main()