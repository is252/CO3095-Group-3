import unittest
from datetime import date, timedelta
from source.task import Task


class TestUS12(unittest.TestCase):
    #ct-us12-01: condition 1 true, condition 2 true
    def testOverdueIncompleteTask(self):
        yesterday = (date.today() - timedelta(days = 1)).strftime("%d/%m/%Y")
        tasks= [{"task_id": 1, "deadline": yesterday, "status": "To Do"}]
        task = Task(tasks = tasks)
        result = task.detect_overdue_tasks()
        self.assertEqual(result, tasks)

    #ct-us12-02: condition 1 true and condition 2 false
    def testOverdueFinishedTask(self):
        yesterday = (date.today() - timedelta(days=1)).strftime("%d/%m/%Y")
        tasks = [{"task_id": 1, "deadline": yesterday, "status": "Completed"}]
        task = Task(tasks = tasks)
        result = task.detect_overdue_tasks()
        self.assertEqual(result, [])

    #ct-us12-03: condition 1 is false, condition 2 not evaluated
    def testNonOverdueTask(self):
        tomorrow = (date.today() + timedelta(days=1)).strftime("%d/%m/%Y")
        tasks = [{"task_id": 1, "deadline": tomorrow, "status": "To Do"}]
        task = Task(tasks = tasks)
        result = task.detect_overdue_tasks()
        self.assertEqual(result, [])

if __name__ == "__main__":
    unittest.main()