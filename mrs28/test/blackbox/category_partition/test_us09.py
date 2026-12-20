import unittest
from source.task import Task

class TestUS09(unittest.TestCase):
    #catpart-us09-01: negative task ID
    def testNegativeTaskID(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(-1, "In Progress")
        self.assertEqual(tasks[0]["status"], "To Do")

    #catpart-us09-02: invalid task ID type
    def testInvalidTaskIDType(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status("1", "In Progress")
        self.assertEqual(tasks[0]["status"], "To Do")

    #catpart-us09-03: boolean task ID
    def testBooleanTaskID(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(True, "In Progress")
        self.assertEqual(tasks[0]["status"], "To Do")

    #catpart-us09-04: a task ID that doesn't exist
    def testNonexistentTaskID(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(2, "In Progress")
        self.assertEqual(tasks[0]["status"], "To Do")

    #catpart-us09-05: an invalid status
    def testInvalidStatus(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, "Cancelled")
        self.assertEqual(tasks[0]["status"], "To Do")

    #catpart-us09-06: an invalid status tyoe
    def testInvalidStatusType(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, 123)
        self.assertEqual(tasks[0]["status"], "To Do")

    #catpart-us09-07: in progress to completed
    def testInProgressToCompleted(self):
        tasks = [{"task_id": 1, "status": "In Progress", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        result = task.update_task_status(1, "Completed")
        self.assertEqual(result["status"], "Completed")
        self.assertEqual(tasks[0]["status"], "Completed")

    #catpart-us09-08: to do to completed
    def testToDoToCompleted(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, "Completed")
        self.assertEqual(tasks[0]["status"], "To Do")

    #catpart-us09-09: in progress to to do
    def testInProgressToDo(self):
        tasks = [{"task_id": 1, "status": "In Progress", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, "To Do")
        self.assertEqual(tasks[0]["status"], "In Progress")

    #catpart-us09-10: completed to in progress
    def testCompletedToInProgress(self):
        tasks = [{"task_id": 1, "status": "Completed", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, "In Progress")
        self.assertEqual(tasks[0]["status"], "Completed")

    #catpart-us09-11: completed to to do
    def testCompletedToDo(self):
        tasks = [{"task_id": 1, "status": "Completed", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, "To Do")
        self.assertEqual(tasks[0]["status"], "Completed")

    #catpart-us09-12: a same status transition
    def testSameStatusTransition(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, "To Do")
        self.assertEqual(tasks[0]["status"], "To Do")

    #catpart-us09-13: one completed dependency
    def testOneCompletedDependency(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [2], "assigned_member": 1}, {"task_id": 2, "status": "Completed", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        result = task.update_task_status(1, "In Progress")
        self.assertEqual(result["status"], "In Progress")
        self.assertEqual(tasks[0]["status"], "In Progress")
        self.assertEqual(tasks[1]["status"], "Completed")

    #catpart-us09-14: mutliple completed dependencies
    def testMultipleCompletedDependencies(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [2, 3], "assigned_member": 1}, {"task_id": 2, "status": "Completed", "dependencies": [], "assigned_member": 1}, {"task_id": 3, "status": "Completed", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        result = task.update_task_status(1, "In Progress")
        self.assertEqual(result["status"], "In Progress")
        self.assertEqual(tasks[0]["status"], "In Progress")
        self.assertEqual(tasks[1]["status"], "Completed")
        self.assertEqual(tasks[2]["status"], "Completed")

    #catpart-us09-15: an unfinished dependency
    def testUnfinishedDependency(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [2], "assigned_member": 1}, {"task_id": 2, "status": "In Progress", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, "In Progress")
        self.assertEqual(tasks[0]["status"], "To Do")
        self.assertEqual(tasks[1]["status"], "In Progress")

    #catpart-us09-16: a dependency that doesn't exist
    def testNonexistentDependency(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [2], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, "In Progress")
        self.assertEqual(tasks[0]["status"], "To Do")

    #catpart-us09-17: moving an unassigned task to in progress
    def testUnassignedTaskToProgress(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": None}]
        task = Task(tasks = tasks)
        result = task.update_task_status(1, "In Progress")
        self.assertEqual(result["status"], "In Progress")
        self.assertEqual(tasks[0]["status"], "In Progress")
        self.assertIsNone(tasks[0]["assigned_member"])

    #catpart-us09-18: moving an unassigned task to completed
    def testUnassignedTaskToCompleted(self):
        tasks = [{"task_id": 1, "status": "In Progress", "dependencies": [], "assigned_member": None}]
        task = Task(tasks=tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, "Completed")
        self.assertEqual(tasks[0]["status"], "In Progress")
        self.assertIsNone(tasks[0]["assigned_member"])

    #catpart-us09-18: valid task status update
    def testValidStatusUpdate(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        result = task.update_task_status(1, "In Progress")
        self.assertEqual(result["task_id"], 1)
        self.assertEqual(result["status"], "In Progress")
        self.assertEqual(result["assigned_member"], 1)
        self.assertEqual(tasks[0]["status"], "In Progress")

if __name__ == "__main__":
    unittest.main()