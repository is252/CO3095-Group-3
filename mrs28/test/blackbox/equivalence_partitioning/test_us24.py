import unittest

from source import task
from source.task import Task

class TestUS24(unittest.TestCase):
    #ep-us24-01: testing a valid subtask creation
    def testValidSubtaskCreation(self):
        tasks = [{"task_id": 1, "subtasks": []}]
        task = Task(tasks = tasks)
        result = task.create_subtask(1, "Develop Form", "Create the login form")
        self.assertEqual(result["subtask_id"], 1)
        self.assertEqual(result["parent_task_id"], 1)
        self.assertEqual(result["name"], "Develop Form")
        self.assertEqual(result["description"], "Create the login form")
        self.assertEqual(result["status"], "To Do")
        self.assertIn(result, tasks[0]["subtasks"])

    #ep-us24-02: testing an invalid parent task ID type
    def testInvalidParentTaskIDType(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.create_subtask("abc", "Develop Form", "Create the login form")

    #ep-us24-03: testing a boolean parent task ID
    def testBooleanParentTaskID(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.create_subtask(True, "Develop Form", "Create the login form")

    #ep-us24-04: testing a negative parent task ID
    def testNegativeParentTaskID(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.create_subtask(-1, "Develop Form", "Create the form")

    #ep-us24-05: testing when the parent task doesnt exist
    def testNonExistentParentTask(self):
        tasks = [{"task_id": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.create_subtask(99, "Develop Form", "Create the form")

    #ep-us24-06: testing when the subtask name is too short
    def testShortSubtaskName(self):
        tasks = [{"task_id": 1, "subtasks": []}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.create_subtask(1, "A", "Create the form")

    #ep-us24-07: tetsing when the subtask name is too long
    def testLongSubtaskName(self):
        tasks = [{"task_id": 1, "subtasks": []}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.create_subtask(1, "A" * 150, "Create the form")

    #ep-us24-08: testing when the description type isnt valid
    def testInvalidDescriptionType(self):
        tasks = [{"task_id": 1, "subtasks": []}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.create_subtask(1, "Develop Form", 123)

    #ep-us24-09: testing when the subtask has a duplicate name
    def testDuplicateSubtaskName(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login", "description": "Design the login page", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.create_subtask(1, "Design Login", "Create another design")

    #ep-us24-10: testing when the parent task doesnt have a subtask list
    def testParentWithoutSubtasks(self):
        tasks = [{"task_id": 1}]
        task = Task(tasks = tasks)
        result = task.create_subtask(1, "Design Login", "Create the form")
        self.assertEqual(result["subtask_id"], 1)
        self.assertIn(result, tasks[0]["subtasks"])

    #ep-us24-11: testing when the parent task has subtasks
    def testExistingSubtasks(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login", "description": "Design the login page", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        result = task.create_subtask(1, "Design Form", "Create the form")
        self.assertEqual(result["subtask_id"], 2)
        self.assertIn(result, tasks[0]["subtasks"])

    #ep-us24-12: testing a valid subtask update
    def testValidSubtaskUpdate(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login", "description": "Design the login page", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        result = task.update_subtask(1, 1, name = "Updated Login", description = "Updated the login design", status = "In Progress")
        self.assertEqual(result["name"], "Updated Login")
        self.assertEqual(result["description"], "Updated the login design")
        self.assertEqual(result["status"], "In Progress")
        self.assertEqual(result, tasks[0]["subtasks"][0])

    #ep-us24-13: testing an invalid parent task ID type
    def testInvalidUpdatedParentIDType(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.update_subtask("abc", 1)

    #ep-us24-14: testing a boolean parent task ID
    def testBooleanUpdatedParentID(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.update_subtask(True, 1)

    #ep-us24-15: testing a negative parent task ID
    def testNegativeUpdatedParentID(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.update_subtask(-1, 1)

    #ep-us24-16: testing a parent task that doesnt exist
    def testNonexistentUpdatedParent(self):
        tasks = [{"task_id": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(99, 1)

    #ep-us24-17: testtesting an invalid subtask ID
    def testInvalidSubtaskID(self):
        tasks = [{"task_id": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(1, -1)

    #ep-us24-18: testing a subtask that doesnt exist
    def testNonexistentSubtask(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login", "description": "Design the login page", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(1, 99)

    #ep-us24-19: testing an invalid updated name
    def testInvalidUpdatedName(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login", "description": "Design the login page", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(1, 1, name = "A")

    #ep-us24-20: testing an invalid status
    def testInvalidStatus(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login", "description": "Design the login page", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(1, 1, status = "Unknown")

if __name__ == "__main__":
    unittest.main()