import unittest
from datetime import date, timedelta
from source.task import Task

class TestUS12(unittest.TestCase):
    def setUp(self):
        self.today = date.today()
        self.yesterday = (self.today - timedelta(days = 1)).strftime("%d/%m/%Y")
        self.tomorrow = (self.today + timedelta(days = 1)).strftime("%d/%m/%Y")
        self.tasks = []
        self.task = Task(tasks = self.tasks)

    #symtest-us12-01: testing an empty task list
    def testEmptyTaskList(self):
        result = self.task.detect_overdue_tasks()
        self.assertEqual(result, [])

    #symtest-us12-02: testing an overdue task woth the status at the To Do stage
    def testOverdueTask(self):
        self.tasks.append({"task_id": 1, "deadline": self.yesterday, "status": "To Do"})
        result = self.task.detect_overdue_tasks()
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0], self.tasks[0])

    #symtest-us12-03: testing an overdue task at the in progress stage
    def testOverdueInProgressTask(self):
        self.tasks.append({"task_id": 1, "deadline": self.yesterday, "status": "In Progress"})
        result = self.task.detect_overdue_tasks()
        self.assertEqual(result, [self.tasks[0]])

    #symtest-us12-04: testing finished tasks that are past the deadline
    def testCompletedTask(self):
        self.tasks.append({"task_id": 1, "deadline": self.yesterday, "status": "Completed"})
        result = self.task.detect_overdue_tasks()
        self.assertEqual(result, [])

    #symtest-us12-05: testing the task thats deadline is today
    def testDeadlineToday(self):
        self.tasks.append({"task_id": 1, "deadline": self.today.strftime("%d/%m/%Y"), "status": "To Do"})
        result = self.task.detect_overdue_tasks()
        self.assertEqual(result, [])

    #symtest-us12-06: testing when a future task deadline
    def testFutureDeadline(self):
        self.tasks.append({"task_id": 1, "deadline": self.tomorrow, "status": "To Do"})
        result = self.task.detect_overdue_tasks()
        self.assertEqual(result, [])

    #symtest-us12-07: testing multiple tasks that have different conditions
    def testMultipleTasks(self):
        self.tasks.append({"task_id": 1, "deadline": self.yesterday, "status": "To Do"})
        self.tasks.append({"task_id": 2, "deadline": self.yesterday, "status": "Completed"})
        self.tasks.append({"task_id": 3, "deadline": self.tomorrow, "status": "To Do"})
        self.tasks.append({"task_id": 4, "deadline": self.yesterday, "status": "In Progress"})
        result = self.task.detect_overdue_tasks()
        self.assertEqual(len(result), 2)
        self.assertEqual(result, [self.tasks[0], self.tasks[3]])
        self.assertEqual(len(self.tasks), 4)

    #symtest-us12-08: testing storing an invali deadline
    def testInvalidDeadline(self):
        self.tasks.append({"task_id": 1, "deadline": "invalid", "status": "To Do"})
        with self.assertRaises(ValueError):
            self.task.detect_overdue_tasks()

if __name__ == "__main__":
    unittest.main()

