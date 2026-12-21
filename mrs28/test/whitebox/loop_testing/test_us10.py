import unittest
from source.task import Task

class TestUS10(unittest.TestCase):
    def makeTasks(self, count):
        return [
            {
                "task_id": i,
                "project_id": 1,
                "name": f"Task {i}",
                "description": "Implement functionality",
                "priority": "High",
                "status": "To Do",
                "assigned_member": 1,
                "deadline": "20/12/2026",
                "estimated_hours": 8
            }
            for i in range(1, count + 1)
        ]
    #LT10-01: zero iterations
    def testZeroTasks(self):
        task = Task(tasks = [])
        result = task.search_tasks()
        self.assertEqual(result, [])

    #LT10-02: one iteration
    def testOneTask(self):
        task = Task(tasks = self.makeTasks(1))
        result = task.search_tasks()
        self.assertEqual(len(result), 1)

    #LT10-03: two iterations
    def testTwoTasks(self):
        task = Task(tasks = self.makeTasks(2))
        result = task.search_tasks()
        self.assertEqual(len(result), 2)

    #LT10-04: five iterations
    def testFiveTasks(self):
        task = Task(tasks = self.makeTasks(5))
        result = task.search_tasks()
        self.assertEqual(len(result), 5)

    #LT10-05: continue on every iteration
    def testNoMatchingTasks(self):
        task = Task(tasks = self.makeTasks(5))
        result = task.search_tasks(keyword = "Database")
        self.assertEqual(result, [])

    #LT10-06: first task matches
    def testFirstTaskMatches(self):
        task = Task(tasks = self.makeTasks(5))
        result = task.search_tasks(keyword = "Task 1")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 1)

    #LT10-07: last task matches
    def testLastTaskMatches(self):
        task = Task(tasks = self.makeTasks(5))
        result = task.search_tasks(keyword = "Task 5")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 5)

    #LT10-08: every iteration matches
    def testAllTaskMatches(self):
        task = Task(tasks = self.makeTasks(5))
        result = task.search_tasks(priority = "High")
        self.assertEqual(len(result), 5)

    #LT10-09: mixed matching outcomes
    def testSomeTasksMatch(self):
        task = Task(tasks = self.makeTasks(5))
        task.tasks[1]["priority"] = "Low"
        task.tasks[3]["priority"] = "Low"
        result = task.search_tasks(priority = "Low")
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["task_id"], 2)
        self.assertEqual(result[1]["task_id"], 4)

if __name__ == '__main__':
    unittest.main()
