import unittest
from datetime import date, timedelta
from source.task import Task

class TestUS12(unittest.TestCase):
    #st-us12-01: testing all the statements
    def testOverdueTask(self):
        yesterday = (date.today() - timedelta(days = 1)).strftime("%d/%m/%Y")
        tasks = [{"task_id": 1, "deadline": yesterday, "status": "To Do"}]
        task = Task(tasks = tasks)
        result = task.detect_overdue_tasks()
        self.assertEqual(result, tasks)

if __name__ == "__main__":
    unittest.main()