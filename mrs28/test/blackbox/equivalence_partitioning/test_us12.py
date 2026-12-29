import unittest
from datetime import date, timedelta
from source.task import Task

class TestUS12(unittest.TestCase):
    def setUp(self):
        self.yesterday = (date.today() - timedelta(days = 1)).strftime("%d/%m/%Y")
        self.today = date.today().strftime("%d/%m/%Y")
        self.tomorrow = (date.today() + timedelta(days = 1)).strftime("%d/%m/%Y")

    #ep-us12-01: testing when there is an overdue task thats not finished
    def testOverdueUnfinishedTask(self):
        tasks = [{"task_id": 1, "deadline": self.yesterday, "status": "To Do"}]
        task = Task(tasks = tasks)
        result = task.detect_overdue_tasks()
        self.assertEqual(result, tasks)

    #ep-us12-02: testing when an overdue task is finished
    def testOverdueCompletedTask(self):
        tasks = [{"task_id": 1, "deadline": self.yesterday, "status": "Completed"}]
        task = Task(tasks = tasks)
        self.assertEqual(task.detect_overdue_tasks(), [])

    #ep-us12-03: testing when the task is due today
    def testTaskDueToday(self):
        tasks = [{"task_id": 1, "deadline": self.today, "status": "To Do"}]
        task = Task(tasks = tasks)
        self.assertEqual(task.detect_overdue_tasks(), [])

    #ep-us12-04: testing a future task
    def testFutureTask(self):
        tasks = [{"task_id": 1, "deadline": self.tomorrow, "status": "In Progress"}]
        task = Task(tasks = tasks)
        self.assertEqual(task.detect_overdue_tasks(), [])

    #ep-us12-05: testing when the deadline is in the wrong format
    def testInvalidDeadlineFormat(self):
        tasks = [{"task_id": 1, "deadline": "2026-12-20", "status": "To Do"}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.detect_overdue_tasks()

    #ep-us12-06: testing when theres an empty task list
    def testEmptyTaskList(self):
        task = Task(tasks = [])
        self.assertEqual(task.detect_overdue_tasks(), [])

if __name__ == "__main__":
    unittest.main()