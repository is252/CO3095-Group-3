import unittest
from source.task import Task

class TestUS24(unittest.TestCase):
    def setUp(self):
        self.tasks = [{"task_id": 1, "name": "Develop System", "subtasks": []}, {"task_id": 2, "name": "Test System"}]
        self.task = Task(tasks = self.tasks)

    #symtest-us24-01: testing an invalid parent ID type
    def testCreateInvalidParentIDType(self):
        with self.assertRaises(ValueError):
            self.task.create_subtask(True, "Design Login", "Design the login")

    #symtest-us24-02: testing a parent ID that isn't a positive number
    def testCreateInvalidPrentID(self):
        with self.assertRaises(ValueError):
            self.task.create_subtask(0, "Design Login", "Design the login")

    #testing when the parent task doesn't exist
    def testCreateNonExistentParent(self):
        with self.assertRaises(ValueError):
            self.task.create_subtask(99, "Design Login", "Design the login")

    #symtest-us25-04: testing when the subtask name is too short
    def testCreateShortName(self):
        with self.assertRaises(ValueError):
            self.task.create_subtask(1, "AB", "Design login")

    #symtest-us24-05: testing when the subtask name is too long
    def testCreateLongName(self):
        with self.assertRaises(ValueError):
            self.task.create_subtask(1, "A" * 101, "Design login")

    #symtest-us24-06: testing an invalid description type
    def testCreateInvalidDescription(self):
        with self.assertRaises(ValueError):
            self.task.create_subtask(1, "Design login", 123)

    #symtest-us24-07: testing a duplicate subtask name
    def testCreateDuplicateName(self):
        self.task.create_subtask(1, "Design login", "Another description")
        with self.assertRaises(ValueError):
            self.task.create_subtask(1, "design login", "Another description")
        self.assertEqual(len(self.tasks[0]["subtasks"]), 1)

    #symtest-us24-08: testing a successful first subtask
    def testCreateSuccessfulSubTask(self):
        result = self.task.create_subtask(1, "Design Login", "Design the login")
        self.assertEqual(result["subtask_id"], 1)
        self.assertEqual(result["parent_task_id"], 1)
        self.assertEqual(result["name"], "Design Login")
        self.assertEqual(result["description"], "Design the login")
        self.assertEqual(result["status"], "To Do")
        self.assertEqual(len(self.tasks[0]["subtasks"]), 1)
        self.assertEqual(self.tasks[0]["subtasks"][0], result)

    #symtest-us24-09: testing a missing list and existing IDs
    def testCreateMultipleSubtasks(self):
        first = self.task.create_subtask(2, "Write Tests", "Write unit tests")
        second = self.task.create_subtask(2, "Run Tests", "Execute unit tests")
        self.assertEqual(first["subtask_id"], 1)
        self.assertEqual(second["subtask_id"], 2)
        self.assertEqual(second["parent_task_id"], 2)
        self.assertEqual(len(self.tasks[1]["subtasks"]), 2)
        self.assertEqual(len(self.tasks[0]["subtasks"]), 0)

    #symtest-us24-10: testing an invalid parent ID
    def testUpdateInvalidParentID(self):
        with self.assertRaises(ValueError):
            self.task.update_subtask(True, 1)
        with self.assertRaises(ValueError):
            self.task.update_subtask(0, 1)

    #symtest-us24-11: testing an invalid subtask ID
    def testUpdateInvalidSubtaskID(self):
        with self.assertRaises(ValueError):
            self.task.update_subtask(1, True)
        with self.assertRaises(ValueError):
            self.task.update_subtask(1, 0)

    #symtest-us24-12: testing when the parent task doesn't exist
    def testUpdateNonExistentParent(self):
        with self.assertRaises(ValueError):
            self.task.update_subtask(99, 1)

    #symtest-us24-13: testing when the subtask doesn't exist
    def testUpdateNonExistentSubtask(self):
        self.task.create_subtask(1, "Design Login", "Design the login")
        with self.assertRaises(ValueError):
            self.task.update_subtask(1, 99)

    #symtest-us24-14: testing when a subtask has an invalid status type
    def testUpdateInvalidStatusType(self):
        self.task.create_subtask(1, "Design Login", "Design the login")
        with self.assertRaises(ValueError):
            self.task.update_subtask(1, 1, status = 123)

    #symtest-us24-15: testing an invalid name length
    def testUpdateInvalidNameLength(self):
        self.task.create_subtask(1, "Design Login", "Design the login")
        with self.assertRaises(ValueError):
            self.task.update_subtask(1, 1, name = "AB", status = "To Do")
        with self.assertRaises(ValueError):
            self.task.update_subtask(1, 1, name = "A" * 101, status = "To Do")

    #symtest-us24-16: testing an invalid description type
    def testUpdateInvalidDescriptionType(self):
        self.task.create_subtask(1, "Design Login", "Design the login")
        with self.assertRaises(ValueError):
            self.task.update_subtask(1, 1, description = 123)

    #symtest-us24-17: thesting an invalid description length
    def testUpdateInvalidDescriptionLength(self):
        self.task.create_subtask(1, "Design Login", "Design the login")
        with self.assertRaises(ValueError):
            self.task.update_subtask(1, 1, description = "")
        with self.assertRaises(ValueError):
            self.task.update_subtask(1, 1, description = "A" * 501)

    #symtest-us24-18: testing an invalid status value
    def testUpdateInvalidStatus(self):
        self.task.create_subtask(1, "Design Login", "Design the login")
        with self.assertRaises(ValueError):
            self.task.update_subtask(1, 1, status = "Pending")

    #symtest-us24-19: testing retaining the existing details
    def testUpdateNoChanges(self):
        original = self.task.create_subtask(1, "Design Login", "Design the login")
        result = self.task.update_subtask(1, 1)
        self.assertEqual(result, original)
        self.assertEqual(result["name"], "Design Login")
        self.assertEqual(result["description"], "Design the login")
        self.assertEqual(result["status"], "To Do")

    #symtest-us24-20: testing updating all the details
    def testUpdateSuccessfulSubtask(self):
        self.task.create_subtask(2, "Design Login", "Design the login")
        self.task.create_subtask(2, "Write Tests", "Write unit tests")
        result = self.task.update_subtask(2, 2, name = "Run Tests", description = "Execute the unit tests", status = "In Progress")
        self.assertEqual(result["subtask_id"], 2)
        self.assertEqual(result["parent_task_id"], 2)
        self.assertEqual(result["name"], "Run Tests")
        self.assertEqual(result["description"], "Execute the unit tests")
        self.assertEqual(result["status"], "In Progress")
        self.assertEqual(self.tasks[1]["subtasks"][1], result)
        self.assertEqual(self.tasks[1]["subtasks"][1], result)
        self.assertEqual(len(self.tasks[1]["subtasks"]), 2)
        self.assertEqual(self.tasks[1]["subtasks"][0]["name"], "Design Login")

if __name__ == "__main__":
    unittest.main()