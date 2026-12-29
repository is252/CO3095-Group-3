import unittest
from typing import cast

from source.task import Task

class TestUS24(unittest.TestCase):
    #ct-us24-01: c1 true, c1 false, c2 true
    def testInvalidParentID(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.create_subtask("1", "Design Login", "Design the login page")
        with self.assertRaises(ValueError):
            task.create_subtask(0, "Design Login", "Design the login page")

    #ct-us24-02: c3 false, c4 true
    def testParentNotFound(self):
        tasks = [{"task_id": 2, "subtasks": []}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.create_subtask(1, "Design Login", "Design the login page")

    #ct-us24-03: c5 true, c5 false and c6 true
    def testInvalidNameLength(self):
        tasks = [{"task_id": 1, "subtasks": []}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.create_subtask(1, "AB", "Design the login page")
        with self.assertRaises(ValueError):
            task.create_subtask(1, "A" * 101, "Design the login page")

    #ct-us24-04: c7 true
    def testInvalidDescriptionType(self):
        tasks = [{"task_id": 1, "subtasks": []}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.create_subtask(1, "Design Login", 123)

    #ct-us24-05: c8 true
    def testMissingSubtaskList(self):
        tasks = [{"task_id": 1}]
        task = Task(tasks = tasks)
        result = task.create_subtask(1, "Design Login", "Design the login page")
        self.assertEqual(tasks[0]["subtasks"], [result])

    #ct-us24-06: c8 false, c9 true
    def testDuplicateSubtaskName(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login"}]}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.create_subtask(1, "Design Login", "Design the login page")

    #ct-us24-07: c9 false, c10 true and false
    def testUnorderedSubtaskIDs(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 2, "name": "Existing Subtask Two"}, {"subtask_id": 1, "name": "Existing Subtask One"}]}]
        task = Task(tasks = tasks)
        result = task.create_subtask(1, "Design Login", "Design the login page")
        self.assertEqual(result["subtask_id"], 3)

    #ct-us24-08: c11 true and false, c12 true
    def testUpdateInvalidParentID(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.update_subtask("1", 1)
        with self.assertRaises(ValueError):
            task.update_subtask(0, 1)

    #ct-us24-09: c13 true and false, c14 true
    def testInvalidSubtaskID(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.update_subtask(1, "1")
        with self.assertRaises(ValueError):
            task.update_subtask(0, 1)

    #ct-us24-10:c15 false and c16 true
    def testUpdateParentNotFound(self):
        tasks = [{"task_id": 2, "subtasks": []}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(1, 1)

    #ct-us24-11: c17 false and c18 true
    def testSubtaskNotFound(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 2, "name": "Design Login", "description": "Design the login page", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(1, 1)

    #ct-us24-12: leaving out the optional arguments
    def testNoChanges(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login", "description": "Design the login page", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        result = task.update_subtask(1, 1)
        self.assertEqual(result["name"], "Design Login")
        self.assertEqual(result["description"], "Design the login page")
        self.assertEqual(result["status"], "To Do")

    #ct-us24-13: leaving the optional arguments
    def testUpdateAllDetails(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login", "description": "Design the login page", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        result = task.update_subtask(1, 1, name = "Updated Login", description = "Updated description", status = "Completed")
        self.assertEqual(result["name"], "Updated Login")
        self.assertEqual(result["description"], "Updated description")
        self.assertEqual(result["status"], "Completed")

    #ct-us24-14: am invalid status type and value
    def testInvalidStatus(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login", "description": "Design the login page", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(1, 1, status = 123)
        with self.assertRaises(ValueError):
            task.update_subtask(1, 1, status = "Invalid")

    #ct-us24-15: testing invalid name length conditions
    def testUpdateInvalidNameLength(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login", "description": "Design the login page", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(1, 1, name = "AB")
        with self.assertRaises(ValueError):
            task.update_subtask(1, 1, name = "A" * 101)

    #ct-us24-16: testing invalid description conditions
    def testUpdateInvalidDescription(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login", "description": "Design the login page", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(1, 1, description = 123)
        with self.assertRaises(ValueError):
            task.update_subtask(1, 1, description = "")
        with self.assertRaises(ValueError):
            task.update_subtask(1, 1, description = "A" * 501)

if __name__ == "__main__":
    unittest.main()