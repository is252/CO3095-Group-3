import unittest
from source.task import Task

class TestUS10BVA(unittest.TestCase):
    tasks = [
        {
            "task_id": 1,
            "project_id": 1,
            "name": "Develop Login",
            "description": "Implement authentication",
            "priority": "High",
            "status": "To Do",
            "assigned_member": 1,
            "deadline": "20/12/2026",
            "estimated_hours": 8,
            "required_skills": ["Python"],
            "dependencies": []
        },
        {
            "task_id": 2,
            "project_id": 1,
            "name": "Write Unit Tests",
            "description": "Test the application",
            "priority": "Medium",
            "status": "Completed",
            "assigned_member": 2,
            "deadline": "25/12/2026",
            "estimated_hours": 5,
            "required_skills": ["Testing"],
            "dependencies": []
        }
    ]

    #the member ID boundaries
    def testNegativeMemberID(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(assigned_member = -1)

    def testZeroMemberID(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(assigned_member = 0)

    def testMinimumMemberID(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(assigned_member = 1)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 1)

    def testAboveMinimumMemberID(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(assigned_member = 2)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 2)

    #the task list boundaries
    def testEmptyTaskList(self):
        task = Task(tasks = [])
        result = task.search_tasks()
        self.assertEqual(len(result), 0)

    def testOneTask(self):
        task = Task(tasks = [self.tasks[0]])
        result = task.search_tasks()
        self.assertEqual(len(result), 1)

    def testTwoTasks(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks()
        self.assertEqual(len(result), 2)

    #the keyword boundaries and edge cases
    def testEmptyKeywords(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(keyword = "")
        self.assertEqual(len(result), 2)

    def testOneCharacterKeyword(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(keyword = "D")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 1)

    def testFullNameKeyword(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(keyword = "Develop Login")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 1)

    def testLongKeyword(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(keyword = "Develop Login System Application")
        self.assertEqual(result, [])

    #sorting the list boundaries
    def testSortEmptyList(self):
        task = Task(tasks = [])
        result = task.search_tasks(sort_by = "estimated_hours")
        self.assertEqual(result, [])

    def testSortOneTask(self):
        task = Task(tasks = [self.tasks[0]])
        result = task.search_tasks(sort_by = "estimated_hours")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["estimated_hours"], 8)

    def testSortTwoTasks(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(sort_by = "estimated_hours")
        self.assertEqual(result[0]["estimated_hours"], 5)
        self.assertEqual(result[1]["estimated_hours"], 8)

if __name__ == "__main__":
    unittest.main()