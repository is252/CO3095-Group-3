import unittest
from source.task import Task

class TestUS09(unittest.TestCase):
    #CT-us09-01: C1 true
    def testBooleanTaskID(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.update_task_status(True, "In Progress")

    #CT-us09-02: C1 false, C2 true
    def testInvalidTaskIDType(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.update_task_status("1", "In Progress")

    #CT-us09-03: C1 false, C2 false, C3 true
    def testNegativeTaskID(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.update_task_status(-1, "In Progress")

    #CT-us09-04: C4 true
    def testInvalidStatus(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, "Cancelled")
        self.assertEqual(tasks[0]["status"], "To Do")

    #CT-us09-05: C5 false, C6 true
    def testNonexistentTask(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(2, "In Progress")
        self.assertEqual(tasks[0]["status"], "To Do")

    #CT-us09-06: C7 true
    def testInvalidStatusTransition(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, "Completed")
        self.assertEqual(tasks[0]["status"], "To Do")

    #CT-us09-07: C8 false, C9 true
    def testNonexistentDependency(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [2], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, "In Progress")
        self.assertEqual(tasks[0]["status"], "To Do")

    #CT-us09-08: C8 true, C9 false, C10 true
    def testUnfinishedDependency(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [2], "assigned_member": 1}, {"task_id": 2, "status": "In Progress", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, "In Progress")
        self.assertEqual(tasks[0]["status"], "To Do")
    #CT-us09-09: C10 false
    def testCompletedDependency(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [2], "assigned_member": 1}, {"task_id": 2, "status": "Completed", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        result = task.update_task_status(1, "In Progress")
        self.assertEqual(result["status"], "In Progress")
        self.assertEqual(tasks[0]["status"], "In Progress")

    #CT-us09-10: C11 true, C12 true
    def testCompletionWithoutAssignedMember(self):
        tasks = [{"task_id": 1, "status": "In Progress", "dependencies": [], "assigned_member": None}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_task_status(1, "Completed")
        self.assertEqual(tasks[0]["status"], "In Progress")

    #CT-us09-11: C11 true, C12 false
    def testCompletionWithAssignedMember(self):
        tasks = [{"task_id": 1, "status": "In Progress", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        result = task.update_task_status(1, "Completed")
        self.assertEqual(result["status"], "Completed")
        self.assertEqual(tasks[0]["status"], "Completed")

    #CT-us09-12: C5 false and true
    def testTaskFoundAfterOtherEntries(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": 1}, {"task_id": 2, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        result = task.update_task_status(2, "In Progress")
        self.assertEqual(result["task_id"], 2)
        self.assertEqual(result["status"], "In Progress")
        self.assertEqual(tasks[0]["status"], "To Do")
        self.assertEqual(tasks[1]["status"], "In Progress")

    #CT-us09-13: valid status update and C11 is false
    def testValidStatusUpdate(self):
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": 1}]
        task = Task(tasks = tasks)
        result = task.update_task_status(1, "In Progress")
        self.assertEqual(result["task_id"], 1)
        self.assertEqual(result["status"], "In Progress")
        self.assertEqual(tasks[0]["status"], "In Progress")

if __name__ == "__main__":
    unittest.main()