import unittest
from unittest import result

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
            "deadline": "2026-12-20",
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
            "deadline": "2026-12-25",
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
            "deadline": "2026-12-28",
            "estimated_hours": 3,
            "required_skills": [],
            "dependencies": []
        }
    ]

    #Test case 1: non-matching keyword
    def testNonMatchingKeyword(self):
        task = Task(tasks = self.tasks.copy())
        result = task.search_tasks(keyword = "Database")
        self.assertEqual(result, [])

    #Test case 2: empty keyword
    def testEmptyKeyword(self):
        task = Task(tasks = self.tasks.copy())
        result = task.search_tasks(keyword = "")
        self.assertEqual(result, self.tasks)

    #Test case 3: uppercase keyword
    def testUppercaseKeyword(self):
        task = Task(tasks = self.tasks.copy())
        result = task.search_tasks(keyword = "LOGIN")
        self.assertEqual(result, [self.tasks[0], self.tasks[1]])

    #Test case 4: incorrect keyword type
    def testInvalidKeywordType(self):
        task = Task(tasks = self.tasks.copy())
        with self.assertRaises(ValueError):
            task.search_tasks(keyword = 123)

    #Test case 5: high priority
    def testHighPriority(self):
        task = Task(tasks = self.tasks.copy())
        result = task.search_tasks(priority = "High")
        self.assertEqual(result, [self.tasks[0]])

    #Test case 6: medium priority
    def testMediumPriority(self):
        task = Task(tasks = self.tasks.copy())
        result = task.search_tasks(priority = "Medium")
        self.assertEqual(result, [self.tasks[1]])

    #Test case 7: invalid priority
    def testInvalidPriority(self):
        task = Task(tasks = self.tasks.copy())
        with self.assertRaises(ValueError):
            task.search_tasks(priority = "Urgent")

    #Test case 8: to do status
    def testToDoStatus(self):
        task = Task(tasks = self.tasks.copy())
        result = task.search_tasks(status = "To Do")
        self.assertEqual(result, [self.tasks[0]])

    #Test case 9: in progress status
    def testInProgressStatus(self):
        task = Task(tasks = self.tasks.copy())
        result = task.search_tasks(status = "In Progress")
        self.assertEqual(result, [self.tasks[2]])

    #Test case 10: completed status
    def testCompletedStatus(self):
        task = Task(tasks = self.tasks.copy())
        result = task.search_tasks(status = "Completed")
        self.assertEqual(result, [self.tasks[1]])

    #Test case 11: invalid status
    def testInvalidStatus(self):
        task = Task(tasks = self.tasks.copy())
        with self.assertRaises(ValueError):
            task.search_tasks(status = "Cancelled")

    #Test case 12: valid assigned member
    def testValidAssignedMember(self):
        task = Task(tasks = self.tasks.copy())
        result = task.search_tasks(assigned_member = 1)
        self.assertEqual(result, [self.tasks[0], self.tasks[2]])

    #Test case 13: zero member ID
    def testZeroMemberIDs(self):
        task = Task(tasks = self.tasks.copy())
        with self.assertRaises(ValueError):
            task.search_tasks(assigned_member = 0)

    #Test case 14: negative member ID
    def testNegativeMemberIDs(self):
        task = Task(tasks = self.tasks.copy())
        with self.assertRaises(ValueError):
            task.search_tasks(assigned_member = -1)

    #Test case 15: incorrect member ID type
    def testInvalidMemberType(self):
        task = Task(tasks = self.tasks.copy())
        with self.assertRaises(ValueError):
            task.search_tasks(assigned_member = "1")

    #Test case 16: valid deadline
    def testValidDeadline(self):
        task = Task(tasks = self.tasks.copy())
        result = task.search_tasks(deadline = "2026-12-20")
        self.assertEqual(result, [self.tasks[0]])

    #Test case 17: invalid deadline format
    def testInvalidDeadline(self):
        task = Task(tasks = self.tasks.copy())
        with self.assertRaises(ValueError):
            task.search_tasks(deadline = "20/12/2026")

    #Test case 18: sort by name
    def testSortByName(self):
        task = Task(tasks = self.tasks.copy())
        result = task.search_tasks(sort_by = "name")
        self.assertEqual(result, [self.tasks[0], self.tasks[1], self.tasks[2]])

    #Test case 19: sort by priority
    def testSortByPriority(self):
        task = Task(tasks = self.tasks.copy())
        result = task.search_tasks(sort_by = "priority")
        self.assertEqual(result, [self.tasks[2], self.tasks[1], self.tasks[0]])

    #Test case 20: sort by status
    def testSortByStatus(self):
        task = Task(tasks = self.tasks.copy())
        result = task.search_tasks(sort_by = "status")
        self.assertEqual(result, [self.tasks[1], self.tasks[2], self.tasks[0]])

    #Test case 21: sort by deadline
    def testSortByDeadline(self):
        task = Task(tasks = [self.tasks[2], self.tasks[0], self.tasks[1]])
        result = task.search_tasks(sort_by = "deadline")
        self.assertEqual(result, [self.tasks[0], self.tasks[1], self.tasks[2]])

    #Test case 22: sort by estimated hours
    def testSortByEstimatedHours(self):
        task = Task(tasks = self.tasks.copy())
        result = task.search_tasks(sort_by = "estimated_hours")
        self.assertEqual(result, [self.tasks[2], self.tasks[1], self.tasks[0]])

    #Test case 23: invalid sorting field
    def testInvalidSortField(self):
        task = Task(tasks = self.tasks.copy())
        with self.assertRaises(ValueError):
            task.search_tasks(sort_by = "budget")

    #Test case: descdending order
    def testDescendingSort(self):
        task = Task(tasks = self.tasks.copy())
        result = task.search_tasks(sort_by = "name", descending = True)
        self.assertEqual(result, [self.tasks[2], self.tasks[1], self.tasks[0]])

    #Test case 25: incorrect descedning type
    def testInvalidDescendingType(self):
        task = Task(tasks = self.tasks.copy())
        with self.assertRaises(ValueError):
            task.search_tasks(sort_by = "name", descending = "True")

    #Test case 26: empty task list
    def testEmptyTaskList(self):
        task = Task(tasks = [])
        result = task.search_tasks()
        self.assertEqual(result, [])

    #Test case 27: one task in the list
    def testOneTask(self):
        task = Task(tasks = [self.tasks[0]])
        result = task.search_tasks()
        self.assertEqual(result, [self.tasks[0]])

    #Test case 28: normal search without filters
    def testNoFilters(self):
        task = Task(tasks = self.tasks.copy())
        result = task.search_tasks()
        self.assertEqual(result, self.tasks)

if __name__ == "__main__":
    unittest.main()