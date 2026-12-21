import unittest
from source.task import Task

class TestUS10(unittest.TestCase):
    #a predefined task records for the testing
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

    #EP10-01
    def testNoFilters(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks()
        self.assertEqual(len(result), 2)

    #EP10-02
    def testValidKeyword(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(keyword = "Login")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 1)

    #EP10-03
    def testNonMatchingKeyword(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(keyword = "Database")
        self.assertEqual(result, [])

    #EP10-04
    def testUppercaseKeyword(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(keyword = "LOGIN")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 1)

    #EP10-05
    def testInvalidKeywordType(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(keyword = 123)

    #EP10-06
    def testValidPriority(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(priority = "High")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 1)

    #EP10-07
    def testInvalidPriority(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(priority = "Urgent")

    #EP10-08
    def testValidStatus(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(status = "Completed")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 2)

    #EP10-09
    def testInvalidStatus(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(status = "Unknown")

    #EP10-10
    def testValidMember(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(assigned_member = 1)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 1)

    #EP10-11
    def testInvalidMember(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(assigned_member = -1)

    #EP10-12
    def testValidDeadline(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(deadline = "25/12/2026")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 2)

    #EP10-13
    def testInvalidDeadline(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(deadline = "2026-12-25")

    #EP10-14
    def testMultipleFilters(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(priority = "High", status = "To Do")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 1)

    #EP10-15
    def testAscendingSort(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(sort_by = "estimated_hours")
        self.assertEqual(result[0]["estimated_hours"], 5)
        self.assertEqual(result[1]["estimated_hours"], 8)

    #EP10-16
    def testDescendingSort(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(sort_by = "estimated_hours", descending = True)
        self.assertEqual(result[0]["estimated_hours"], 8)
        self.assertEqual(result[1]["estimated_hours"], 5)

    #EP10-17
    def testInvalidSortField(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(sort_by = "Invalid")

if __name__ == "__main__":
    unittest.main()