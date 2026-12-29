import unittest
from source.task import Task

class TestUS10(unittest.TestCase):
    #existing tasks with different values so that not the matching and non-matching records can e tested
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

    #ST10-01: executing the error for a keyword that is not text
    def testInvalidKeyword(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(keyword = 123)

    #ST10-02: executing the invalid priority error
    def testInvalidPriority(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(priority = "Urgent")

    #ST10-03: executing the invalid status error
    def testInvalidStatus(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(status = "Unknown")

    #ST10-04: execute the invalid member ID error
    def testInvalidMember(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(assigned_member = 0)

    #ST10-05: executing the deadline format validation and its exception handling statements
    def testInvalidDeadline(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(deadline = "9/12/2026")

    #ST10-06: checkgin that an unsupported sorting field is rejected
    def testInvalidSortField(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(sort_by = "unknown")

    #ST10-07: checking that the descending has to be a boolean value
    def testInvalidDescending(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(descending = "yes")

    #ST10-08: executing keyword filtering and skip the tasks that doesn't have a keyword
    def testKeywordFilter(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(keyword = "Login")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 1)

    #ST10-09: executing priority filtering and its continue statement
    def testPriorityFilter(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(priority = "High")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 1)

    #ST10-10: executing status filtering and its continue statement
    def testStatusFilter(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(status = "Completed")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 2)

    #ST10-11: executing filtering by assigned team member
    def testMemberFilter(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(assigned_member = 1)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 1)

    #ST10-12: executing deadline parsing and deadline filtering
    def testDeadlineFilter(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(deadline = "25/12/2026")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 2)

    #ST10-13: executing the priority ordering dictionary and the statement that sorts tasks by priority
    def testSortByPriority(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(sort_by = "priority")
        self.assertEqual(result[0]["task_id"], 2)
        self.assertEqual(result[1]["task_id"], 1)

    #ST10-14: executing the seperate name sorting staement
    def testSortByName(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(sort_by = "name")
        self.assertEqual(result[0]["task_id"], 1)
        self.assertEqual(result[1]["task_id"], 2)

    #ST10-15: executing the general sorting statement using estimated hours as the sorting field
    def testSortByHours(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(sort_by = "estimated_hours")
        self.assertEqual(result[0]["task_id"], 2)
        self.assertEqual(result[1]["task_id"], 1)

    #st-us10-16: running a statement that sort the tasks by htier deadline
    def testSortByDeadline(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(sort_by = "deadline")
        self.assertEqual(result[0]["task_id"], 1)
        self.assertEqual(result[1]["task_id"], 2)

if __name__ == "__main__":
    unittest.main()