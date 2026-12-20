import unittest
from asyncio import tasks
from unittest import result

from source.task import Task

class TestUS09(unittest.TestCase):
    #ST-us09-01: checking that a task ID thats entered in a text format is rejected
    def testInvalidTaskType(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.update_task_status("1", "In Progress")

    #ST-us09-02: checking that a negative tasK ID is rejected
    def testInvalidTaskIDValue(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.update_task_status(-1, "In Progress")

    #ST-us09-03: trying to update a task using an invalid status
    def testInvalidStatus(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.update_task_status(1, "Pending")

    #ST-us09-04: trying to update a task that doesn't exist
    def testTaskNotFound(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.update_task_status(1, "In Progress")

    #ST-us09-05: checking that a task can't go straight from to do to completed
    def testInvalidStatusTransition(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, "Completed")
        self.assertEqual(tasks[0]["status"], "To Do")

    #ST06-us09-06: checking what happens when a dependency doesnt exist
    def testDependencyNotFound(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [2], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, "In Progress")
        self.assertEqual(tasks[0]["status"], "To Do")

    #ST-us09-07: checking that an unfnished dependency prevents the update
    def testUnfinishedDependency(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [2], "assigned_member": 1}, {"task_id": 2, "status": "In Progress", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, "In Progress")
        self.assertEqual(tasks[0]["status"], "To Do")

    #ST-us09-08: checking that an unasisgned task can't be completed
    def testCompletionWithoutAssignedMember(self):
        tasks = [{"task_id": 1, "status": "In Progress", "dependencies": [], "assigned_member": None}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, "Completed")
        self.assertEqual(tasks[0]["status"], "In Progress")

    #ST-us09-09: complete an assigned task when the dependnecy is finished
    def testSuccessfulStatusUpdate(self):
        tasks = [{"task_id": 1, "status": "In Progress", "dependencies": [2], "assigned_member": 1}, {"task_id": 2, "status": "Completed", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        result = task.update_task_status(1, "Completed")
        self.assertEqual(result["status"], "Completed")
        self.assertEqual(tasks[0]["status"], "Completed")

if __name__ == '__main__':
    unittest.main()