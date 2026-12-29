import unittest
from source.task import Task

class TestUS24(unittest.TestCase):
    #lt-us24-01: testing 0 oarent tasks
    def test0ParentTasks(self):
        tasks = []
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.create_subtask(1, "New Subtask", "Write tests")
        with self.assertRaises(ValueError):
            task.update_subtask(1, 1, status = "Completed")

    #lt-us24-02: testing one parent and 0 subtasks
    def test0Subtasks(self):
        tasks = [{"task_id": 1, "subtasks": []}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.update_subtask(1, 1, status = "Completed")
        result = task.create_subtask(1, "New Subtask", "Write tests")
        self.assertEqual(result["subtask_id"], 1)

    #lt-us24-03: testing 1 iteration
    def test1Subtask(self):
        subtasks = [{"subtask_id": 1, "name": "subtask One", "description": "Write tests", "status": "To Do"}]
        tasks = [{"task_id": 1, "subtasks": subtasks}]
        task = Task(tasks = tasks)
        result = task.create_subtask(1, "New Subtask", "Write tests")
        self.assertEqual(result["subtask_id"], 2)
        result = task.update_subtask(1, 1, status = "Completed")
        self.assertEqual(result["status"], "Completed")

    #lt-us24-04: ttesting 2 subtask iterations
    def test2Subtasks(self):
        subtasks = [{"subtask_id": 1, "name": "Subtask One", "description": "Write tests", "status": "To Do"}, {"subtask_id": 2, "name": "Subtask Two", "description": "Write tests", "status": "To Do"}]
        tasks= [{"task_id": 1, "subtasks": subtasks}]
        task = Task(tasks = tasks)
        result = task.create_subtask(1, "New Subtask", "Write tests")
        self.assertEqual(result["subtask_id"], 3)

    #lt-us23-05: testing multiple subtask iterations
    def testMultipleSubtasks(self):
        subtasks = [{"subtask_id": 1, "name": "Subtask One", "description": "Write tests", "status": "To Do"},
                    {"subtask_id": 2, "name": "Subtask Two", "description": "Write tests", "status": "To Do"},
                    { "subtask_id": 3, "name": "Subtask Three", "description": "Write tests", "status": "To Do"}]
        tasks = [{"task_id": 1, "subtasks": subtasks}]
        task = Task(tasks = tasks)
        result = task.create_subtask(1, "New Subtask", "Write tests")
        self.assertEqual(result["subtask_id"], 4)
        result = task.update_subtask(1, 3, status = "Completed")
        self.assertEqual(result["status"], "Completed")

    #lt-us24-06: testing 2 parent iterations
    def test2ParentTasks(self):
        tasks = [{"task_id": 1}, {"task_id": 2}]
        task = Task(tasks = tasks)
        result = task.create_subtask(2, "New Subtask", "Write tests")
        self.assertEqual(result["parent_task_id"], 2)
        result = task.update_subtask(2, 1, status = "Completed")
        self.assertEqual(result["status"], "Completed")

    #lt-us24-07: testing multiple parent task iterations
    def testMultipleParentTasks(self):
        tasks = [{"task_id": 1}, {"task_id": 2}, {"task_id": 3}]
        task = Task(tasks = tasks)
        result = task.create_subtask(3, "New Subtask", "Write tests")
        self.assertEqual(result["parent_task_id"], 3)
        result = task.update_subtask(3, 1, status = "Completed")
        self.assertEqual(result["status"], "Completed")

if __name__ == "__main__":
    unittest.main()