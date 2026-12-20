import unittest
from source.task import Task

class TestUS09(unittest.TestCase):
    #BVA-us09-01: the task ID is under 0
    def testNegativeTaskID(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(-1, "In Progress")

    #BVA-us09-02: task ID at 0
    def testZeroTaskID(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(0, "In Progress")

    #BVA-us09-03: task ID at the minimum
    def testMinimumTaskID(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        result = task.update_task_status(1, "In Progress")
        self.assertEqual(result["status"], "In Progress")

    #BVA-us09-04: task ID is above the minimum
    def testAboveMinimumTaskID(self):
        tasks = [{"task_id": 2, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        result = task.update_task_status(2, "In Progress")
        self.assertEqual(result["status"], "In Progress")

    #BVA-us09-05: an empty task list
    def testEmptyTaskList(self):
        tasks = []
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, "In Progress")

    #BVA-us09-06: a list that has one task only
    def testOneTask(self):
        tasks = [{"task_id": 1, "status": "In Progress", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        result = task.update_task_status(1, "Completed")
        self.assertEqual(result["status"], "Completed")

    #BVA-us09-07: a list that has 2 tasks only
    def testTwoTasks(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": 1}, {"task_id": 2, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        result = task.update_task_status(2, "In Progress")
        self.assertEqual(result["status"], "In Progress")
        self.assertEqual(tasks[0]["status"], "To Do")

    #BVA-us09-08: a task that has no depenendencues
    def testZeroDependencies(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        result = task.update_task_status(1, "In Progress")
        self.assertEqual(result["status"], "In Progress")

    #BVA-us09-09: a task that has one completed dependency
    def testOneDependency(self):
        tasks = [{"task_id": 1, "status": "Completed", "dependencies": [], "assigned_member": 1}, {"task_id": 2, "status": "To Do", "dependencies": [1], "assigned_member": 1}]
        task = Task(tasks = tasks)
        result = task.update_task_status(2, "In Progress")
        self.assertEqual(result["status"], "In Progress")

    #BVA-us09-10: a task that has 2 finished dependencies
    def testTwoDependencies(self):
        tasks = [{"task_id": 1, "status": "Completed", "dependencies": [], "assigned_member": 1}, {"task_id": 2, "status": "Completed", "dependencies": [], "assigned_member": 1}, {"task_id": 3, "status": "To Do", "dependencies": [1, 2], "assigned_member": 1}]
        task = Task(tasks = tasks)
        result = task.update_task_status(3, "In Progress")
        self.assertEqual(result["status"], "In Progress")

    #BVA-us09-11: 0 unfinished dependnecies
    def testZeroUnfinishedDependencies(self):
        tasks = [{"task_id": 1, "status": "Completed", "dependencies": [], "assigned_member": 1}, {"task_id": 2, "status": "Completed", "dependencies": [], "assigned_member": 1}, {"task_id": 3, "status": "In Progress", "dependencies": [1, 2], "assigned_member": 1}]
        task = Task(tasks = tasks)
        result = task.update_task_status(3, "Completed")
        self.assertEqual(result["status"], "Completed")

    #BVA-us09-12: 1 unfinished dependency
    def testOneUnfinishedDependencies(self):
        tasks = [{"task_id": 1, "status": "Completed", "dependencies": [], "assigned_member": 1}, {"task_id": 2, "status": "In Progress", "dependencies": [], "assigned_member": 1}, {"task_id": 3, "status": "To Do", "dependencies": [1, 2], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(3, "In Progress")
        self.assertEqual(tasks[2]["status"], "To Do")

    #BVA-us09-13: 2 unfinished dependencies
    def testTwoUnfinishedDependencies(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": 1}, {"task_id": 2, "status": "In Progress", "dependencies": [], "assigned_member": 1}, {"task_id": 3, "status": "To Do", "dependencies": [1, 2], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(3, "In Progress")
        self.assertEqual(tasks[2]["status"], "To Do")

    #BVA-us09-14: 1 missing dependency
    def testOneMissingDependency(self):
        tasks = [{"task_id": 1, "status": "Completed", "dependencies": [], "assigned_member": 1}, {"task_id": 2, "status": "To Do", "dependencies": [1, 99], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(2, "In Progress")
        self.assertEqual(tasks[1]["status"], "To Do")

    #BVA-us09-15: 2 missing deendencies
    def testTwoMissingDependency(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [98, 99], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, "In Progress")
        self.assertEqual(tasks[0]["status"], "To Do")

if __name__ == '__main__':
    unittest.main()