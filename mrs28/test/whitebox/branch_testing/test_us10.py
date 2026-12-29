import unittest
from source.task import Task

class TestUS10(unittest.TestCase):
    #existing tasks with different values for testing filters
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
            "name": "Write Unit Tests",
            "description": "Test the application",
            "priority": "Medium",
            "status": "Completed",
            "assigned_member": 2,
            "deadline": "25/12/2026",
            "estimated_hours": 5
        },
        {
            "task_id": 3,
            "project_id": 1,
            "name": "Create Documentation",
            "description": "Document the login system",
            "priority": "Low",
            "status": "In Progress",
            "assigned_member": 1,
            "deadline": "28/12/2026",
            "estimated_hours": 3
        }
    ]
    #BT10-01: skip all optional filters and return every task
    def testNoFilters(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks()
        self.assertEqual(result, self.tasks)

    #BT10-02: skipping the search loop when no tasks exist
    def testEmptyTaskList(self):
        task = Task(tasks = [])
        result = task.search_tasks()
        self.assertEqual(result, [])

    #BT10-03: exercise the branch that rejects non text keywords
    def testInvalidKeyword(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(keyword = 123)

    #BT10-04: exercise the invalid priority branch
    def testInvalidPriority(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(priority = "Urgent")

    #BT10-05: exercise the invalid status branch
    def testInvalidStatus(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(status = "Unknown")

    #BT10-06: exercise the invalid member ID branch
    def testInvalidMember(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(assigned_member = 0)

    #BT10-07: exercise the invalid deadline format branch
    def testInvalidDeadline(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(deadline = "9/12/2026")

    #BT10-08: exercise the branch that rejects unknown sort fields
    def testInvalidSortField(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(sort_by = "unknown")

    #BT10-09: exercise the branch that rejects non boolean direction
    def testInvalidDescending(self):
        task = Task(tasks = self.tasks)
        with self.assertRaises(ValueError):
            task.search_tasks(descending = "yes")

    #BT10-10: find a keyword in the task name
    def testKeywordInName(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(keyword = "Develop")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 1)

    #BT10-11: find a keyword in the description instead of the name
    def testKeywordInDescription(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(keyword = "authentication")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 1)

    #BT10-12: take the continue branch for every task
    def testKeywordNotFound(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(keyword = "Database")
        self.assertEqual(result, [])

    #BT10-13: keep matching priorities and skip the other priorities
    def testPriorityFilter(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(priority = "High")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 1)

    #BT10-14: keep matching statuses and skip the other statuses
    def testStatusFilter(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(status = "Completed")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 2)

    #BT10-15: exercise both matching and non matching member IDs
    def testMemberFilter(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(assigned_member = 1)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["task_id"], 1)
        self.assertEqual(result[1]["task_id"], 3)

    #BT10-16: exercise both matching and non matching deadlines
    def testDeadlineFilter(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(deadline = "25/12/2026")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["task_id"], 2)

    #BT10-17: take the first sorting bramch for priority
    def testSortByPriority(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(sort_by = "priority")
        self.assertEqual(result[0]["task_id"], 3)
        self.assertEqual(result[1]["task_id"], 2)
        self.assertEqual(result[2]["task_id"], 1)

    #BT10-18: take the second sorting branch for task names
    def testSortByName(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(sort_by = "name")
        self.assertEqual(result[0]["task_id"], 3)
        self.assertEqual(result[1]["task_id"], 1)
        self.assertEqual(result[2]["task_id"], 2)

    #BT10-29: take the general sorting branch using estomated hours
    def testSortByHours(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(sort_by = "estimated_hours")
        self.assertEqual(result[0]["task_id"], 3)
        self.assertEqual(result[1]["task_id"], 2)
        self.assertEqual(result[2]["task_id"], 1)

    #BT10-20: checking the descending sorting revereses the order
    def testDescendingSort(self):
        task = Task(tasks = self.tasks)
        result = task.search_tasks(sort_by = "estimated_hours", descending = True)
        self.assertEqual(result[0]["task_id"], 1)
        self.assertEqual(result[1]["task_id"], 2)
        self.assertEqual(result[2]["task_id"], 3)

    #bt10-us10-21: exercising the sorting branch for task deadline
    def testSortByDeadline(self):
        tasks = [self.tasks[2], self.tasks[0], self.tasks[1]]
        task = Task(tasks = tasks)
        result = task.search_tasks(sort_by = "deadline")
        self.assertEqual(result[0]["task_id"], 1)
        self.assertEqual(result[1]["task_id"], 2)
        self.assertEqual(result[2]["task_id"], 3)

if __name__ == '__main__':
    unittest.main()