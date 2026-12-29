import unittest
from unittest import result

from source.task import Task

class TestUS09(unittest.TestCase):
    def setUp(self):
        self.tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        self.task = Task(self.tasks)

    #symtest-us09-01: testing a boolean task ID
    def testBooleanTaskID(self):
        with self.assertRaises(ValueError):
            self.task.update_task_status(True, "In Progress")

    #symtest-us09-02: testing an invalid task ID type
    def testInvalidTaskIDType(self):
        with self.assertRaises(ValueError):
            self.task.update_task_status("1", "In Progress")

    #symtest-us09-03: testing the task ID when its not a positive number
    def testInvalidTaskID(self):
        with self.assertRaises(ValueError):
            self.task.update_task_status(0, "In Progress")

    #symtest-us09-04: testing an invalid status
    def testInvalidStatus(self):
        with self.assertRaises(ValueError):
            self.task.update_task_status(1, "Pending")

    #symtest-us09-05: testing when a task doesn't exist
    def testNonExistentTask(self):
        with self.assertRaises(ValueError):
            self.task.update_task_status(99, "In Progress")

    #symtest-us09-06: testing when the task list is empty
    def testEmptyTaskList(self):
        self.tasks.clear()
        with self.assertRaises(ValueError):
            self.task.update_task_status(1, "In Progress")

    #symtest-us09-07: testing skipping a status
    def testSkippingStatus(self):
        with self.assertRaises(ValueError):
            self.task.update_task_status(1, "Completed")
        self.assertEqual(self.tasks[0]["status"], "To Do")

    #symtest-us09-08: testing a backwards status transistion
    def testBackwardsTransition(self):
        self.tasks[0]["status"] = "In Progress"
        with self.assertRaises(ValueError):
            self.task.update_task_status(1, "To Do")
        self.assertEqual(self.tasks[0]["status"], "In Progress")

    #symtest-us09-09: testing a finshed task transition
    def testCompletedTaskTransition(self):
        self.tasks[0]["status"] = "Completed"
        with self.assertRaises(ValueError):
            self.task.update_task_status(1, "In Progress")
        self.assertEqual(self.tasks[0]["status"], "Completed")

    #symtest-us09-10: testing a statust transition to the same status
    def testSameStatusTransition(self):
        with self.assertRaises(ValueError):
            self.task.update_task_status(1, "To Do")
        self.assertEqual(self.tasks[0]["status"], "To Do")

    #symtest-us09-11: testing when a dependency doesnt exist
    def testNonExistentDependency(self):
        self.tasks[0]["dependencies"] = [99]
        with self.assertRaises(ValueError):
            self.task.update_task_status(1, "In Progress")
        self.assertEqual(self.tasks[0]["status"], "To Do")

    #symtest-us09-12: tetsing when a dependency isn't finished
    def testUnfinishedDependency(self):
        self.tasks[0]["dependencies"] = [2]
        self.tasks.append({"task_id": 2, "status": "In Progress", "dependencies": [], "assigned_member": 1})
        with self.assertRaises(ValueError):
            self.task.update_task_status(1, "In Progress")
        self.assertEqual(self.tasks[0]["status"], "To Do")

    #symtest-us09-13: testing completion without an assigned member
    def testCompletionWithoutMember(self):
        self.tasks[0]["status"] = "In Progress"
        self.tasks[0]["assigned_member"] = None
        with self.assertRaises(ValueError):
            self.task.update_task_status(1, "Completed")
        self.assertEqual(self.tasks[0]["status"], "In Progress")

    #symtest-us09-14: testing a successful transition without any dependencies
    def testSuccessfulInProgress(self):
        self.tasks[0]["assigned_member"] = None
        result = self.task.update_task_status(1, "In Progress")
        self.assertEqual(result["task_id"], 1)
        self.assertEqual(result["status"], "In Progress")
        self.assertEqual(self.tasks[0]["status"], "In Progress")

    #symtest-us09-15: testing successful completion
    def testSuccessfulCompletion(self):
        self.tasks[0]["status"] = "In Progress"
        result = self.task.update_task_status(1, "Completed")
        self.assertEqual(result["task_id"], 1)
        self.assertEqual(result["status"], "Completed")
        self.assertEqual(result["assigned_member"], 1)
        self.assertEqual(self.tasks[0]["status"], "Completed")

    #symtest-us09-16: tetsing multiple dependencies that are finished
    def testMultipleCompletedDependencies(self):
        self.tasks[0]["status"] = "In Progress"
        self.tasks[0]["dependencies"] = [2, 3]
        self.tasks.append({"task_id": 2, "status": "Completed", "dependencies": [], "assigned_member": 1})
        self.tasks.append({"task_id": 3, "status": "Completed", "dependencies": [], "assigned_member": 1})
        result = self.task.update_task_status(1, "Completed")
        self.assertEqual(result["task_id"], 1)
        self.assertEqual(result["status"], "Completed")
        self.assertEqual(result["dependencies"], [2, 3])
        self.assertEqual(self.tasks[0]["status"], "Completed")
        self.assertEqual(self.tasks[1]["status"], "Completed")
        self.assertEqual(self.tasks[2]["status"], "Completed")

if __name__ == "__main__":
    unittest.main()