import unittest
from source.task import Task

class TestUS10CategoryPartition(unittest.TestCase):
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
            "name": "Test Login",
            "description": "Test authentication",
            "priority": "Medium",
            "status": "Completed",
            "assigned_member": 2,
            "deadline": "25/12/2026",
            "estimated_hours": 5,
            "required_skills": ["Testing"],
            "dependencies": [1]
        },
        {
            "task_id": 3,
            "project_id": 1,
            "name": "Write Documentation",
            "description": "Write user guide",
            "priority": "Low",
            "status": "In Progress",
            "assigned_member": 1,
            "deadline": "28/12/2026",
            "estimated_hours": 3,
            "required_skills": [],
            "dependencies": []
        }
    ]

    #catpart-01
    def testNoFilters(self):
        task = Task(tasks = self.tasks)
        result= task.search_tasks()
        self.assertEqual(len(result), 3)

    #catpart-02
    def testHighPriority(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(keyword ="Login", priority = "High", status = "To Do")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 1)

    #catpasrt-03
    def testCompletedLogin(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(keyword ="Login", priority = "Medium", status = "Completed")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 2)

    #catpart-04
    def testNoMatchingCombination(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(keyword ="Login", priority = "Low")
        self.assertEqual(result, [])

    #catpart10-05
    def testMemeberPriorityAndStatus(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(priority = "High", status = "To Do", assigned_member = 1)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 1)

    #catpart10-06
    def testDeadlinePriorityAndStatus(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(priority = "Medium", status = "Completed", deadline = "25/12/2026")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 2)

    #catpart10-07
    def testKeywordAscendingSort(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(keyword = "Login", sort_by = "estimated_hours", descending = False)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["estimated_hours"], 5)
        self.assertEqual(result[1]["estimated_hours"], 8)

    #catpart10-08
    def testKeywordDescendingSort(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(keyword = "Login", sort_by = "estimated_hours", descending = True)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["estimated_hours"], 8)
        self.assertEqual(result[1]["estimated_hours"], 5)

    #catpart10-09
    def testKeywordInvalidPriority(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(keyword = "Login", priority = "Urgent")

    #catpart10-10
    def testKeywordInvalidStatus(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(keyword = "Login", priority = "High", status = "Unknown")

    #catpart10-11
    def testInvalidMemberID(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(assigned_member = -1)

    #catpart10-12
    def testEmptyTaskList(self):
        task = Task(tasks = [])
        result = task.search_tasks()
        self.assertEqual(result, [])

if __name__ == "__main__":
    unittest.main()