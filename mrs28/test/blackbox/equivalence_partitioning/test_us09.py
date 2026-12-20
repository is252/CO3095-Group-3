import unittest
from unittest import result

from source.task import Task

class TestUS09(unittest.TestCase):
    #EP-US09-01: valid transition to in progress
    def testValidInProgress(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        result = task.update_task_status(1, "In Progress")
        self.assertEqual(result["status"], "In Progress")

    #EP-us09-02: valid transition to completed
    def testValidCompleted(self):
        tasks = [{"task_id": 1, "status": "In Progress", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        result = task.update_task_status(1, "Completed")
        self.assertEqual(result["status"], "Completed")

    #EP-us09-03: an invalid task ID type
    def testInvalidTaskIDType(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.update_task_status("abc", "In Progress")

    #EP-us09-04: a boolean task ID
    def testBooleanTaskID(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.update_task_status(True, "In Progress")

    #EP-us09-05: a negative task ID
    def testNegativeTaskID(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.update_task_status(-1, "In Progress")

    #EP-us09-06: a nonexistent task
    def testNonexistentTask(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(99, "In Progress")

    #EP-us09-07: an invalid task status
    def testInvalidStatus(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, "Cancelled")

    #EP-us09-08: an invalid status type
    def testInvalidStatusType(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, 123)

    #EP-us09-09: skipping the in progress status
    def testSkippingStatus(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, "Completed")
        self.assertEqual(tasks[0]["status"], "To Do")

    #EP-us09-10: a backwards status transition
    def testBackwardsTransition(self):
        tasks = [{"task_id": 1, "status": "In Progress", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, "To Do")
            self.assertEqual(tasks[0]["status"], "In Progress")

    #EP-us09-11: changing a completed task
    def testCompletedTaskTransition(self):
        tasks = [{"task_id": 1, "status": "Completed", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, "In Progress")
        self.assertEqual(tasks[0]["status"], "Completed")

    #EP-us09-12: changing to the same status
    def testSameStatusTransition(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, "To Do")

    #EP-us09-13: a completed task dependency
    def testCompletedDependnecy(self):
        tasks = [{"task_id": 1, "status": "Completed", "dependencies": [], "assigned_member": 1}, {"task_id": 2, "status": "To Do", "dependencies": [1], "assigned_member": 1}]
        task = Task(tasks = tasks)
        result = task.update_task_status(2, "In Progress")
        self.assertEqual(result["status"], "In Progress")

    #EP-us09-14: an unfinished task dependency
    def testUnfinishedDependency(self):
        tasks = [{"task_id": 1, "status": "In Progress", "dependencies": [], "assigned_member": 1}, {"task_id": 2, "status": "To Do", "dependencies": [1], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(2, "In Progress")
        self.assertEqual(tasks[1]["status"], "To Do")

    #EP-us09-15: a nonexistednt task dependency
    def testNonexistentDependency(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [99], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, "In Progress")
        self.assertEqual(tasks[0]["status"], "To Do")

    #EP-us09-16: finishing a task without an assigned member
    def testCompletionWithoutMember(self):
        tasks = [{"task_id": 1, "status": "In Progress", "dependencies": [], "assigned_member": None}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, "Completed")
        self.assertEqual(tasks[0]["status"], "In Progress")

    #EP-us09-17: starting a task that doesn't have an assigned member
    def testStartingWithoutMember(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": None}]
        task = Task(tasks = tasks)
        result = task.update_task_status(1, "In Progress")
        self.assertEqual(result["status"], "In Progress")

if __name__ == "__main__":
    unittest.main()