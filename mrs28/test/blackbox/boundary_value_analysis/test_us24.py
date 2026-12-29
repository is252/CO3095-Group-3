import unittest
from typing import cast

from demo import tasks
from source.task import Task

class TestUS24(unittest.TestCase):
    #bva-us24-01: testing a parent task ID of 0
    def testParentIDOf0(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.create_subtask(0, "Design Login", "Create the form")

    #bva-us24-02: testing a parent task id of 1
    def testParentID1(self):
        tasks = [{"task_id": 1, "subtasks": []}]
        task = Task(tasks = tasks)
        result = task.create_subtask(1, "Design Login", "Create the form")
        self.assertEqual(result["parent_task_id"], 1)

    #bva-us24-03: testing a name length of 2
    def testNameLengthOf2(self):
        tasks = [{"task_id": 1, "subtasks": []}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.create_subtask(1, "AB", "Create the form")

    #bva-us24-04: tetsing a name length od 3
    def testNameLengthOf3(self):
        tasks = [{"task_id": 1, "subtasks": []}]
        task = Task(tasks = tasks)
        result = task.create_subtask(1, "ABC", "Create the form")
        self.assertEqual(result["name"], "ABC")

    #bva-us24-05: testing a name length of 4
    def testNameLengthOf4(self):
        tasks = [{"task_id": 1, "subtasks": []}]
        task = Task(tasks = tasks)
        result = task.create_subtask(1, "ABCD", "Create the form")
        self.assertEqual(result["name"], "ABCD")

    #bva-us24-06: testing a name with a length of 99
    def testNameLengthOf99(self):
        tasks = [{"task_id": 1, "subtasks": []}]
        task = Task(tasks = tasks)
        result = task.create_subtask(1, "A" * 99, "Create the form")
        self.assertEqual(result["name"], "A" * 99)

    #bva-us24-07: testing a name with a length of 100
    def testNameLengthOf100(self):
        tasks = [{"task_id": 1, "subtasks": []}]
        task = Task(tasks = tasks)
        result = task.create_subtask(1, "A" * 100, "Create the form")
        self.assertEqual(result["name"], "A" * 100)

    #bva-us24-08: testing a name with a length of 101
    def testNameLengthOf101(self):
        tasks = [{"task_id": 1, "subtasks": []}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.create_subtask(1, "A" * 101, "Create the form")

    #bva-us24-09: testing a sybtask of 0
    def testSubtaskID0(self):
        tasks = [{"task_id": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(1, 0)

    #bva-us24-10: testing a subtask ID of 1
    def testSubtaskID1(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login", "description": "Create the form", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        result = task.update_subtask(1, 1, status = "In Progress")
        self.assertEqual(result["subtask_id"], 1)
        self.assertEqual(result["status"], "In Progress")

    #bva-us24-11: testing an updated description with a length of 0
    def testDescriptionLengthOf0(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login", "description": "Create the form", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(1, 1, description = "")

    #bva-us24-12: testing an updated description with a length of 1
    def testDescriptionLengthOf1(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login", "description": "Create the form", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        result = task.update_subtask(1, 1, description = "A")
        self.assertEqual(result["description"], "A")

    #bva-us24-13: testing an updated description with a length of 2
    def testDescriptionLengthOf2(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login", "description": "Create the form", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        result = task.update_subtask(1, 1, description = "AB")
        self.assertEqual(result["description"], "AB")

    #bva-us24-14: testing an updated description with a length of 499
    def testDescriptionLengthOf499(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login", "description": "Create the form", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        result = task.update_subtask(1, 1, description = "A" * 499)
        self.assertEqual(result["description"], "A" * 499)

    #bva-us24-15: testing an updated description with a length of 500
    def testDescriptionLengthOf500(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login", "description": "Create the form", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        result = task.update_subtask(1, 1, description = "A" * 500)
        self.assertEqual(result["description"], "A" * 500)

    #bva-us24-16: testing an updated description with a length of 501
    def testDescriptionLengthOf501(self):
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "name": "Design Login", "description": "Create the form", "status": "To Do"}]}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(1, 1, description = "A" * 501)

if __name__ == "__main__":
    unittest.main()