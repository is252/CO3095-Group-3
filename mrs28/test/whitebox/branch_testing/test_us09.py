import unittest
from source.task import Task

class TestUS09(unittest.TestCase):
    #BT-us09:01: checking both validation rules for the task ID
    def testInvalidTaskID(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.update_task_status("1", "In Progress")
        with self.assertRaises(ValueError):
            task.update_task_status(-1, "In Progress")

    #BT-us09-02: checking that an unsupported status is rejected
    def testInvalidStatus(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.update_task_status(1, "Pending")

    #BT-us09-03: searching the task list without dinsing the right ID
    def testTaskNotFound(self):
        tasks = [{"task_id": 2, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, "In Progress")

    #BT-us09-04: checking that a task can't skipp in progress
    def testInvalidStatusTransition(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, "Completed")
        self.assertEqual(tasks[0]["status"], "To Do")

    #BT-us09-05: checking what happens when a dependency can't be found
    def testDependencyNotFound(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [2], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, "In Progress")
        self.assertEqual(tasks[0]["status"], "To Do")

    #BT-us09-06: checking that an unfinished dependency stops the update
    def testUnfinishedDependency(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [2], "assigned_member": 1}, {"task_id": 2, "status": "In Progress", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, "In Progress")
        self.assertEqual(tasks[0]["status"], "To Do")

    #BT-us09-07: updating the task when its dependency has been finished
    def testCompletedDependency(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [2], "assigned_member": 1}, {"task_id": 2, "status": "Completed", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        result = task.update_task_status(1, "In Progress")
        self.assertEqual(result["status"], "In Progress")

    #BT-us09-08: checking that an uassigned task can't be finished
    def testCompletionWithoutMember(self):
        tasks = [{"task_id": 1, "status": "In Progress", "dependencies": [], "assigned_member": None}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, "Completed")
        self.assertEqual(tasks[0]["status"], "In Progress")

    #BT-us09-09: completing a task thast already has an assigned member
    def testCompletionWithMember(self):
        tasks = [{"task_id": 1, "status": "In Progress", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        result = task.update_task_status(1, "Completed")
        self.assertEqual(result["status"], "Completed")

    #BT-us09-10: finding the right task after checking another task
    def testFindCorrectTask(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [2], "assigned_member": 1}, {"task_id": 2, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        result = task.update_task_status(2, "In Progress")
        self.assertEqual(result["task_id"], 2)
        self.assertEqual(result["status"], "In Progress")
        self.assertEqual(tasks[0]["status"], "To Do")

    #BT-us09-11: checking that all the dependencies are finished before updating
    def testMultipleDependencies(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [2, 3], "assigned_member": 1}, {"task_id": 2, "status": "Completed", "dependencies": [], "assigned_member": 1}, {"task_id": 3, "status": "Completed", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        result = task.update_task_status(1, "In Progress")
        self.assertEqual(result["status"], "In Progress")

    #BT-us09-12: updating an usassigned task that has no dependencies
    def testSuccessfulStatusUpdate(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": None}]
        task = Task(tasks = tasks)
        result = task.update_task_status(1, "In Progress")
        self.assertEqual(result["status"], "In Progress")
        self.assertEqual(result["assigned_member"], None)

if __name__ == "__main__":
    unittest.main()
