import unittest
from datetime import date, timedelta
from source.task import Task

class TestUS12(unittest.TestCase):
    #bva-us12-01: testing a deadline thats after the date
    def testDeadlineYesterday(self):
        yesterday = (date.today() - timedelta(days = 1)).strftime("%d/%m/%Y")
        tasks = [{"task_id": 1, "deadline": yesterday, "status": "To Do"}]
        task = Task(tasks = tasks)
        result = task.detect_overdue_tasks()
        self.assertEqual(result, tasks)

    #bva-us12-02: testing a deadline thats due today
    def testDeadlineToday(self):
        today = date.today().strftime("%d/%m/%Y")
        tasks = [{"task_id": 1, "deadline": today, "status": "To Do"}]
        task = Task(tasks = tasks)
        result = task.detect_overdue_tasks()
        self.assertEqual(result, [])

    #bva-us12-03: testing a deadline thats due tomorrow
    def testDeadlineTomorrow(self):
        tomorrow = (date.today() + timedelta(days = 1)).strftime("%d/%m/%Y")
        tasks = [{"task_id": 1, "deadline": tomorrow, "status": "To Do"}]
        task = Task(tasks = tasks)
        result = task.detect_overdue_tasks()
        self.assertEqual(result, [])

if __name__ == "__main__":
    unittest.main()