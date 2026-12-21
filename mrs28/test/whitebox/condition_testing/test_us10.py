import unittest
from source.task import Task

class TestUs10(unittest.TestCase):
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
            "estimated_hours": 8
        },
        {
            "task_id": 2,
            "project_id": 1,
            "name": "Write Tests",
            "description": "Test login functionality",
            "priority": "Medium",
            "status": "Completed",
            "assigned_member": 2,
            "deadline": "25/12/2026",
            "estimated_hours": 5
        },
        {
            "task_id": 3,
            "project_id": 1,
            "name": "Write Documentation",
            "description": "Document the application",
            "priority": "Low",
            "status": "In Progress",
            "assigned_member": 1,
            "deadline": "28/12/2026",
            "estimated_hours": 3
        }
    ]

    #CT10-01: optional conditions false
    def testNoFilters(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks()
        self.assertEqual(len(result), 3)

    #CT10-02: condition 2 true
    def testInvalidKeyword(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(keyword = 123)

    #CT10-03: condition 4 true
    def testInvalidPriority(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(priority = "Urgent")

    #CT10-04: condition 6 true
    def testInvalidStatus(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(status = "Unknown")

    #CT10-05: condition 8 true
    def testMemberNotInteger(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(assigned_member = "1")

    #CT10-06: condition 9 true
    def testMemberIDZero(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(assigned_member = 0)

    #CT10-07: condition 11 true
    def testNonCanonicalDeadline(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(deadline = "20261220")

    #CT10-08: condition 13 true
    def testInvalidSortField(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(sort_by = "unknown")

    #CT10-09: condition 14 true
    def testInvalidDescending(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(descending = "True")

    #CT10-10: conditiion 16 false
    def testKeywordInName(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(keyword = "Develop")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 1)

    #CT10-11: condition 16 true and condition 17 false
    def testKeywordInDescription(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(keyword = "authentication")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 1)

    #CT10-12: condition 16 true , condition 17 true
    def testKeywordNotFound(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(keyword = "Database")
        self.assertEqual(result, [])

    #CT10-13: condition 19 true and false
    def testPriorityFilter(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(priority = "High")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 1)

    #CT10-14: condition 21 true and false
    def testStatusFilter(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(status = "Completed")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 2)

    #CT10-15: condition 23 true and false
    def testMemberFilter(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(assigned_member = 1)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["task_id"], 1)
        self.assertEqual(result[1]["task_id"], 3)

    #CT10-16: condition 26 true and false
    def testDeadlineFilter(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(deadline = "25/12/2026")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 2)

    #CT10-17: condition 26 true
    def testSortByPriority(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(sort_by = "priority")
        self.assertEqual(result[0]["priority"], "Low")
        self.assertEqual(result[1]["priority"], "Medium")
        self.assertEqual(result[2]["priority"], "High")

    #CT10-18: condition 27 false
    def testSortByName(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(sort_by = "name")
        self.assertEqual(result[0]["task_id"], 1)
        self.assertEqual(result[1]["task_id"], 3)
        self.assertEqual(result[2]["task_id"], 2)

    #CT10-19: condition 28 true
    def testSortByEstimatedHours(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(sort_by = "estimated_hours")
        self.assertEqual(result[0]["estimated_hours"], 3)
        self.assertEqual(result[1]["estimated_hours"], 5)
        self.assertEqual(result[2]["estimated_hours"], 8)

    #CT10-20: the descending sorting
    def testDescendingSort(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(sort_by = "estimated_hours", descending = True)
        self.assertEqual(result[0]["estimated_hours"], 8)
        self.assertEqual(result[1]["estimated_hours"], 5)
        self.assertEqual(result[2]["estimated_hours"], 3)

    #CT10-21: the combined filter conditions
    def testCombinedFilters(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(keyword = "Login", priority = "High", status = "To Do", assigned_member = 1, deadline = "20/12/2026")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 1)

if __name__ == "__main__":
    unittest.main()