import unittest
from datetime import date, timedelta
from source.task import Task

class TestUS12(unittest.TestCase):
    #bt-us12-01: running the true branch for an overdue task
    def testOverdueTask(self):
        yesterday = (date.today() - timedelta(days = 1)).strftime("%d/%m/%Y")
        tasks = [{"task_id": 1, "deadline": yesterday, "status": "To Do"}]
        task = Task(tasks = tasks)
        result = task.detect_overdue_tasks()
        self.assertEqual(result, tasks)

    #bt-us12-02: running th efalse bramch for a task that isn't overdue
    def testNonOverdueTask(self):
        tomorrow = (date.today() + timedelta(days = 1)).strftime("%d/%m/%Y")
        tasks = [{"task_id": 1, "deadline": tomorrow, "status": "To Do"}]
        task = Task(tasks = tasks)
        result = task.detect_overdue_tasks()
        self.assertEqual(result, [])

if __name__ == "__main__":
    unittest.main()