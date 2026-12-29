import unittest
from source.task import Task

class TestUS24(unittest.TestCase):
    def setUp(self):
        self.tasks = [{"task_id": 1, "name": "Develop Login", "subtasks": [{"subtask_id": 1, "parent_task_id": 1, "name": "Design Login", "description": "Design the login page", "status": "To Do"}]}, {"task_id": 2, "name": "Develop Dashboard"}]

    #catpart-us24-01: tetsing an invalid parent task ID type
    def testInvalidParentTaskIDType(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.create_subtask("1", "Develop Form", "Create the login form")

    #catpart-us24-02: tetsing when a parent task doesn't exist
    def testNonExistingParentTask(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.create_subtask(99, "Develop Form", "Create the login form")

    #catpart-us24-03: tetsing a valid subtask cration
    def testValidSubtaskCreation(self):
        task = Task(tasks = self.tasks)
        result = task.create_subtask(1, "Develop Form", "Create the login form")
        self.assertEqual(result["subtask_id"], 2)
        self.assertEqual(result["parent_task_id"], 1)
        self.assertEqual(result["name"], "Develop Form")
        self.assertEqual(result["description"], "Create the login form")
        self.assertEqual(result["status"], "To Do")
        self.assertIn(result, self.tasks[0]["subtasks"])

    #catpart-us24-04: testing when a parent task doesnt have a subtask list
    def testParentTaskWithoutSubtaskList(self):
        task = Task(tasks = self.tasks)
        result = task.create_subtask(2, "Design Dashboard", "Design the dashboard")
        self.assertEqual(result["subtask_id"], 1)
        self.assertEqual(result["parent_task_id"], 2)
        self.assertIn("subtasks", self.tasks[1])
        self.assertIn(result, self.tasks[1]["subtasks"])

    #catpart-us24-05: when thers a duplicate subtask name
    def testDuplicateSubtaskName(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.create_subtask(1, "Design Login", "Another login design")

    #catpart-us24-06: when a subtask name is less than the minimum length
    def testShortSubtaskName(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.create_subtask(1, "AB", "Create the login form")

    #catpart-us24-07: tetsing an invalid description type
    def testInvalidDescriptionType(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.create_subtask(1, "Develop Form", 123)

    #catpart-us25-08: when there are no changes
    def testNoChanges(self):
        task = Task(tasks = self.tasks)
        original_subtask = self.tasks[0]["subtasks"][0].copy()
        result = task.update_subtask(1, 1)
        self.assertEqual(result, original_subtask)

    #catpart-us24-09: when the subtask has a negative ID
    def testNegativeSubtaskID(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(1, -1)

    #catpart-us24-10: a subtask id that doesn't exist
    def testNonexistentSubtaskID(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(1, 99)

    #catpart-us24-11: when the updated name isn't long enough
    def testInvalidUpdatedNameLength(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(1, 1, name = "AB")

    #catpart-us24-12: when the updated description is empty
    def testEmptyUpdatedDescription(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(1, 1, description = "")

    #catpart-us24-13: an invalid status
    def testInvalidStatus(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(1, 1, status = "Unknown")

    #catpart-us24-14: a valid subtask update to the in progress stage
    def testValidInProgressUpdate(self):
        task = Task(tasks = self.tasks)
        result = task.update_subtask(1, 1, name = "Updated Login Design", description = "Update the login page design", status = "In Progress")
        self.assertEqual(result["name"], "Updated Login Design")
        self.assertEqual(result["description"], "Update the login page design")
        self.assertEqual(result["status"], "In Progress")
        self.assertEqual(result["subtask_id"], 1)
        self.assertEqual(result["parent_task_id"], 1)
        self.assertEqual(result, self.tasks[0]["subtasks"][0])

    #catpart-us24-15: a valid subtask update to the completed stage
    def testValidCompletedUpdate(self):
        task = Task(tasks = self.tasks)
        self.tasks[0]["subtasks"][0]["status"] = "In Progress"
        result = task.update_subtask(1,1, status = "Completed")
        self.assertEqual(result["status"], "Completed")
        self.assertEqual(result["name"], "Design Login")
        self.assertEqual(result["description"], "Design the login page")
        self.assertEqual(result, self.tasks[0]["subtasks"][0])

if __name__ == "__main__":
    unittest.main()