import unittest
from unittest import result

from source.task import Task

class TestUS09(unittest.TestCase):
    #L1: finding the task using loop testing
    #LT-us09-01: checking L1 when there aren't any tasks to search through
    def testEmptyTaskList(self):
        task = Task(tasks = [])
        with self.assertRaises(ValueError):
            task.update_task_status(1, "In Progress")

    #LT-us09-02: chekcing L1 when the task is found on the first pass
    def testOneTask(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        result = task.update_task_status(1, "In Progress")
        self.assertEqual(result["status"], "In Progress")

    #LT-us09-03: checking L1 when the task is found on the 2nd pass
    def testTwoTasks(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": 1}, {"task_id": 2, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        result = task.update_task_status(2, "In Progress")
        self.assertEqual(result["status"], "In Progress")
        self.assertEqual(tasks[0]["status"], "To Do")

    #LT-us09-04: checking L1 when the task is found on the 5th pass
    def testMultipleTasks(self):
        tasks = []
        for i in range(1, 6):
            tasks.append({"task_id": i, "status": "To Do", "dependencies": [], "assigned_member": 1})
        task = Task(tasks = tasks)
        result = task.update_task_status(5, "In Progress")
        self.assertEqual(result["status"], "In Progress")
        self.assertEqual(result["task_id"], 5)

    #L3: testing the inner loop with 1 dependency
    #LT-us09-05: checkingL3 when the dependency is found on the 1st pass
    def testDependencyFoundFirst(self):
        tasks = [{"task_id": 2, "status": "Completed", "dependencies": [], "assigned_member": 1}, {"task_id": 1, "status": "To Do", "dependencies": [2], "assigned_member": 1}]
        task = Task(tasks = tasks)
        result = task.update_task_status(1, "In Progress")
        self.assertEqual(result["status"], "In Progress")

    #LT-us09-06: checking L3 when the dependency is found on the 2nd pass
    def testDependencyFoundSecond(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [2], "assigned_member": 1}, {"task_id": 2, "status": "Completed", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        result = task.update_task_status(1, "In Progress")
        self.assertEqual(result["status"], "In Progress")

    #LT-us09-07: checking L3 when the dependency if its found on the 5th pass
    def testDependencyFoundFifth(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [5], "assigned_member": 1}]
        for i in range(2, 6):
            tasks.append({"task_id": i, "status": "Completed", "dependencies": [], "assigned_member": 1})
        task = Task(tasks = tasks)
        result = task.update_task_status(1, "In Progress")
        self.assertEqual(result["status"], "In Progress")

    #L2: testing the outer loop with different numbers of dependencies
    #LT-us09-08: checking that L2 is skipped when the task has no dependencies
    def testNoDependencies(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        result = task.update_task_status(1, "In Progress")
        self.assertEqual(result["status"], "In Progress")

    #LT-us09-09: checking L2 when the task has 1 dependency
    def testOneDependency(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [2], "assigned_member": 1}, {"task_id": 2, "status": "Completed", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        result = task.update_task_status(1, "In Progress")
        self.assertEqual(result["status"], "In Progress")

    #LT-us09-10: checking L2 when the task has 2 dependencies
    def testTwoDependencies(self):
        tasks = [{"task_id": 2, "status": "Completed", "dependencies": [], "assigned_member": 1}, {"task_id": 3, "status": "Completed", "dependencies": [], "assigned_member": 1}, {"task_id": 1, "status": "To Do", "dependencies": [2, 3], "assigned_member": 1}]
        task = Task(tasks = tasks)
        result = task.update_task_status(1, "In Progress")
        self.assertEqual(result["status"], "In Progress")

    #LT-us09-11: checking L2 when the task has 5 dependencies
    def testMultipleDependencies(self):
        tasks = []
        for i in range(2, 7):
            tasks.append({"task_id": i, "status": "Completed", "dependencies": [], "assigned_member": 1})
        tasks.append({"task_id": 1, "status": "To Do", "dependencies": [2, 3, 4, 5, 6], "assigned_member": 1})
        task = Task(tasks=tasks)
        result = task.update_task_status(1, "In Progress")
        self.assertEqual(result["status"], "In Progress")

if __name__ == "__main__":
    unittest.main()
