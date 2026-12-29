import unittest
from datetime import date, timedelta
from source.task import Task

class TestUS12(unittest.TestCase):
    yesterday = (date.today() - timedelta(days = 1)).strftime("%d/%m/%Y")
    today = date.today().strftime("%d/%m/%Y")
    tomorrow = (date.today() + timedelta(days = 1)).strftime("%d/%m/%Y")

    #catpart-us12-01: an empty task list
    def testEmptyTaskList(self):
        task = Task(tasks = [])
        result = task.detect_overdue_tasks()
        self.assertEqual(result, [])

    #catpart-us12-02: multiple tasks with mixed deadlines and statuses
    def testMultipleTasks(self):
        tasks = [{"task_id": 1, "deadline": self.yesterday, "status": "To Do"},
                 {"task_id": 2, "deadline": self.yesterday, "status": "In Progress"},
                 {"task_id": 3, "deadline": self.yesterday, "status": "Completed"},
                 {"task_id": 4, "deadline": self.today, "status": "To Do"},
                 {"task_id": 5, "deadline": self.tomorrow, "status": "In Progress"},]
        task = Task(tasks = tasks)
        result = task.detect_overdue_tasks()
        self.assertEqual(len(result), 2)
        self.assertEqual(result, [tasks[0], tasks[1]])

    #catpart-us12-03: invalid deadline format
    def testInvalidDeadlineFormat(self):
        tasks = [{"task_id": 1, "deadline": "2026-12-20", "status": "To Do"}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.detect_overdue_tasks()

    #catpart-us12-04: an overdue to do task
    def testOverdueToDoTask(self):
        tasks = [{"task_id": 1, "deadline": self.yesterday, "status": "To Do"}]
        task = Task(tasks = tasks)
        result = task.detect_overdue_tasks()
        self.assertEqual(result, [tasks[0]])

    #catpart-us12-05: an overdue in progress task
    def testOverdueInProgressTask(self):
        tasks = [{"task_id": 1, "deadline": self.yesterday, "status": "In Progress"}]
        task = Task(tasks = tasks)
        result = task.detect_overdue_tasks()
        self.assertEqual(result, [tasks[0]])

    #catpart-us12-06: a task thats finished before the current date
    def testPastCompletedTask(self):
        tasks = [{"task_id": 1, "deadline": self.yesterday, "status": "Completed"}]
        task = Task(tasks = tasks)
        result = task.detect_overdue_tasks()
        self.assertEqual(result, [])

    #catpart-us12-07:: a task thats at the to do stage thats due today
    def testTodayToDoTask(self):
        tasks = [{"task_id": 1, "deadline": self.today, "status": "To Do"}]
        task = Task(tasks = tasks)
        result = task.detect_overdue_tasks()
        self.assertEqual(result, [])

    #catpart-us12-08: a task thats at the in progress stage thats due today
    def testTodayInProgressTask(self):
        tasks = [{"task_id": 1, "deadline": self.today, "status": "In Progress"}]
        task = Task(tasks = tasks)
        result = task.detect_overdue_tasks()
        self.assertEqual(result, [])

    #catpart-us12-09: a finished task thats due today
    def testTodayCompletedTask(self):
        tasks = [{"task_id": 1, "deadline": self.today, "status": "Completed"}]
        task = Task(tasks = tasks)
        result = task.detect_overdue_tasks()
        self.assertEqual(result, [])

    #catpart-us12-10: a future to do task
    def testFutureToDoTask(self):
        tasks = [{"task_id": 1, "deadline": self.tomorrow, "status": "To Do"}]
        task = Task(tasks = tasks)
        result = task.detect_overdue_tasks()
        self.assertEqual(result, [])

    #catpart-us12-11: testing a future in profress task
    def testFutureInProgressTask(self):
        tasks = [{"task_id": 1, "deadline": self.tomorrow, "status": "In Progress"}]
        task = Task(tasks = tasks)
        result = task.detect_overdue_tasks()
        self.assertEqual(result, [])

    #catpart-us12-12: a future completed task
    def testFutureCompletedTask(self):
        tasks = [{"task_id": 1, "deadline": self.tomorrow, "status": "Completed"}]
        task = Task(tasks = tasks)
        result = task.detect_overdue_tasks()
        self.assertEqual(result, [])

if __name__ == "__main__":
    unittest.main()