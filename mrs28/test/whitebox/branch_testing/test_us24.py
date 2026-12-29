import unittest
from source.task import Task

class TestUS24(unittest.TestCase):
    #bt-us24-01: testing the true branch of an invalid parent ID
    def testInvalidParentTaskID(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.create_subtask(-1, "Design Login", "Create the form")

    #bt-us24-02: testing the branches the the parent task can't be found
    def testNonexistentParentTask(self):
        tasks = [{"task_id": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.create_subtask(99, "Design Login", "Create the form")

    #bt-us24-03: tetsing the tru branch of an invalid name length
    def testInvalidSubtaskName(self):
        tasks = [{"task_id": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.create_subtask(1, "A", "Create the form")

    #bt-us24-034: testing the treu branch of an invalid description type
    def testInvalidDescriptionType(self):
        tasks = [{"task_id": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.create_subtask(1, "Design Login", 123)

    #bt-us24-05: testing the true branch of a duplicated name
    def testDuplicatedSubtaskName(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login"}]}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.create_subtask(1, "Design Login", "Create the form")

    #bt-us24-06: testing the branch where a subtask list is made
    def testParentWithoutSubtasks(self):
        tasks = [{"task_id": 1}]
        task = Task(tasks = tasks)
        result = task.create_subtask(1, "Design Login", "Create the form")
        self.assertEqual(result["subtask_id"], 1)
        self.assertEqual(result["status"], "To Do")

    #bt-us24-07: testing both the branches of the subtask ID generation
    def testExistingSubtasks(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 3, "name": "Design Login"}, {"subtask_id": 1, "name": "Design Dashboard"}]}]
        task = Task(tasks = tasks)
        result = task.create_subtask(1, "Design Settings", "Create the settings page")
        self.assertEqual(result["subtask_id"], 4)

    #bt-us24-08: tetsing the true branch of an invalid parent ID
    def testInvalidUpdatedParentID(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.update_subtask(-1, 1)

    #bt-us24-09: tetsing the true branch of an invalid subtask ID
    def testInvalidSubtaskID(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.update_subtask(1, -1)

    #bt-us24-10: testing the branches when the parent isn't found
    def testNonexistentUpdatedParent(self):
        tasks = [{"task_id": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(99, 1)

    #bt-us24-11: testing the branches when the subtask can't be found
    def testNonexistentSubtask(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1}]}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(1, 99)

    #bt-us24-12: testing the true brnaches of keeping the existing values
    def testKeepingTheExistingValue(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login", "description": "Create the form", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        result = task.update_subtask(1, 1)
        self.assertEqual(result["name"], "Design Login")
        self.assertEqual(result["description"], "Create the form")
        self.assertEqual(result["description"], "Create the form")
        self.assertEqual(result["status"], "To Do")

    #bt-us24-13: testing the flase branches of keeping the existing values
    def testSuccessfulUpdate(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login", "description": "Create the form", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        result = task.update_subtask(1, 1, name = "Update Login", description = "Update the form", status = "In Progress")
        self.assertEqual(result["name"], "Update Login")
        self.assertEqual(result["description"], "Update the form")
        self.assertEqual(result["status"], "In Progress")

    #bt-us24-14: tetsing the true branch of an invalid status type
    def testInvalidStatusType(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login", "description": "Create the form", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(1, 1, status = 123)

    #bt-us24-15: testing the true branch of an invalid name length
    def testInvalidUpdatedName(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login", "description": "Create the form", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(1, 1, name = "A")

    #bt-us24-16: testing the true branch of an invalid description type
    def testInvalidUpdatedDescriptionType(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login", "description": "Create the form", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(1, 1, description = 123)

    #bt-us24-17: testing the true bracnch of an invalid description length
    def testInvalidDescriptionLength(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login", "description": "Create the form", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(1, 1, description = "")

    #bt-us24-18: testing the true branch of an invalid status
    def testAnInvalidStatus(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login", "description": "Create the form", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(1, 1, status = "Unknown")

if __name__ == "__main__":
    unittest.main()

if __name__ == "__main__":
    unittest.main()