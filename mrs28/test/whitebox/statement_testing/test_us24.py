import unittest
from source.task import Task

class TestUS24(unittest.TestCase):
    #st-us24-01: testing an invalid parent task ID
    def testInvalidParentTaskID(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.create_subtask(-1, "Design Login", "Create the form")

    #st-us24-02: testing a parent task that doesnt exist
    def testNonexistentParentTask(self):
        tasks = [{"task_id": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.create_subtask(99, "Design Login", "Create the form")

    #st-us24-03:testing an invlaid subtask name
    def testInvalidSubtaskName(self):
        tasks = [{"task_id": 1, "subtasks": []}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.create_subtask(1, "A", "Create the form")

    #st-us24-04: testing an invalid description type
    def testInvalidDescriptionType(self):
        tasks = [{"task_id": 1, "description": ""}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.create_subtask(1, "Design Login", 123)

    #st-us24-05: testing a subtask with a duplicate name
    def testDuplicateSubtaskName(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login", "description": "Create the form", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.create_subtask(1, "Design Login", "Create another form")

    #st-us24-06: tetsing a aprent that doesnt have a subtask list
    def testParentWithoutSubtasks(self):
        tasks = [{"task_id": 1}]
        task = Task(tasks = tasks)
        result = task.create_subtask(1, "Design Login", "Create the form")
        self.assertEqual(result["subtask_id"], 1)
        self.assertEqual(result["status"], "To Do")
        self.assertIn(result, tasks[0]["subtasks"])

    #st-us24-07: testing successful creation and update
    def testExistingSubtasks(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login", "description": "Create the form", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        result = task.create_subtask(1, "Design Dashboard", "Create the dashboard")
        self.assertEqual(result["subtask_id"], 2)
        self.assertIn(result, tasks[0]["subtasks"])
        result = task.update_subtask(1, 2)
        self.assertEqual(result["name"], "Design Dashboard")
        self.assertEqual(result["description"], "Create the dashboard")
        self.assertEqual(result["status"], "To Do")

    #st-us24-08: testing an invalid updated parent ID
    def testInvalidUpdatedParentID(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.update_subtask(-1, 1)

    #st-us24-09: tetsing an invalid subtask id
    def testInvalidSubtaskID(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.update_subtask(1, -1)

    #st-us24-10: testing an update dparent that doesn texist
    def testNonexistentUpdatedParent(self):
        tasks = [{"task_id": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(99, 1)

    #st-us24-11: testing a subtask that doesnt exist
    def testNonexistentSubtask(self):
        tasks = [{"task_id": 1, "subtasks": []}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(1, 99)

    #st-us24-12: testing an invalid status type
    def testInvalidStatusType(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login", "description": "Create the form", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(1, 1, status = 123)

    #st-us24-13: testing an invalid updated name
    def testInvalidUpdatedName(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login", "description": "Create the form", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(1, 1, name = "A")

    #st-us24-14: testing an invalid updated description type
    def testInvalidUpdatedDescriptionType(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login", "description": "Create the form", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(1, 1, description = 123)

    #st-us24-15: testing an invalid updated description length
    def testInvalidDescriptionLength(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login", "description": "Create the form", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(1, 1, description = "")

    #st-us24-16: testing an invalid status
    def testInvalidStatus(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login", "description": "Create the form", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(1, 1, status = "Unknown")

    #st-us24-17: testing an empty subtask description
    def testEmptySubtaskDescription(self):
        tasks = [{"task_id": 1, "subtasks": []}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.create_subtask(1, "Subtask One", "")

    #st-us24-18: testing when an updated subtask name is invalid
    def testInvalidUpdatedSubtaskNameType(self):
        tasks = [{"task_id": 1, "subtasks": []}]
        task = Task(tasks = tasks)
        task.create_subtask(1, "Subtask One", "Finish testing")
        with self.assertRaises(ValueError):
            task.update_subtask(1, 1, name = 123)

if __name__ == "__main__":
    unittest.main()