import unittest
from source.task import Task

class TestUS10(unittest.TestCase):
    def setUp(self):
        self.tasks = [{"task_id": 1, "name": "Design System", "description": "Create architecture", "priority": "High", "status": "To Do", "assigned_member": 1, "deadline": "20/12/2026", "estimated_hours": 8}, {"task_id": 2, "name": "Implement System", "description": "Develop software", "priority": "Medium", "status": "In Progress", "assigned_member": 2, "deadline": "05/01/2027", "estimated_hours": 12}, {"task_id": 3, "name": "check software", "description": "Test the system", "priority": "Low", "status": "Completed", "assigned_member": 1, "deadline": "25/12/2026", "estimated_hours": 4}]
        self.task = Task(tasks = self.tasks)

    #symtest-us10-01: testing an invalid keyword stype
    def testInvalidKeyword(self):
        with self.assertRaises(ValueError):
            self.task.search_tasks(keyword = 123)

    #symtest-us10-02: tetsing an invalid priority
    def testInvalidPriority(self):
        with self.assertRaises(ValueError):
            self.task.search_tasks(priority = "Urgent")

    #symtest-us10-03; testing an invalid status
    def testInvalidStatus(self):
        with self.assertRaises(ValueError):
            self.task.search_tasks(status = "Pending")

    #symtest-us10-04: testing an invalid member ID type
    def testInvalidMemberIDType(self):
        with self.assertRaises(ValueError):
            self.task.search_tasks(assigned_member = True)

    #symtest-us10-05: testing a member ID thats not a positive number
    def testInvalidMemberID(self):
        with self.assertRaises(ValueError):
            self.task.search_tasks(assigned_member = -1)

    #symtest-us10-06: testing an invalid deadline format
    def testInvalidDeadline(self):
        with self.assertRaises(ValueError):
            self.task.search_tasks(deadline = "2020-12-20")

    #symtest-us10-07: testing a non canonical date
    def testNonCanonicalDeadline(self):
        with self.assertRaises(ValueError):
            self.task.search_tasks(deadline = "5/12/2027")

    #symtest-us10-08: testing an invalid sorting field
    def testInvalidSortingField(self):
        with self.assertRaises(ValueError):
            self.task.search_tasks(sort_by = "budget")

    #symtest-us10-09: testing an invalid sorting order
    def testInvalidDescending(self):
        with self.assertRaises(ValueError):
            self.task.search_tasks(descending = "True")

    #symtest-us10-10: testing no search filters
    def testNoFilters(self):
        result = self.task.search_tasks()
        self.assertEqual(len(result), 3)
        self.assertEqual(result, self.tasks)

    #symtest-us10-11: testing the keyword matching
    def testKeywordSearch(self):
        result = self.task.search_tasks(keyword = "SYSTEM")
        self.assertEqual(len(result), 3)
        self.assertEqual(result, self.tasks)
        result = self.task.search_tasks(keyword = "architecture")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0], self.tasks[0])

    #symtest-us10-12: testing a keyword that doesnt match
    def testNoMatchingKeyword(self):
        result = self.task.search_tasks(keyword = "database")
        self.assertEqual(result, [])

    #symtest-us10-13: testing the combined search filters
    def testCombinedFilters(self):
        result = self.task.search_tasks(keyword = "system", priority = "High", status = "To Do", assigned_member = 1, deadline = "20/12/2026")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0], self.tasks[0])
        result = self.task.search_tasks(status = "Completed")
        self.assertEqual(result, [self.tasks[2]])
        result = self.task.search_tasks(assigned_member = 2)
        self.assertEqual(result, [self.tasks[1]])
        result = self.task.search_tasks(deadline = "25/12/2026")
        self.assertEqual(result, [self.tasks[2]])

    #symtest-us10-14: testing sorting by priority
    def testSortByPriority(self):
        result = self.task.search_tasks(sort_by = "priority")
        self.assertEqual(result, [self.tasks[2], self.tasks[1], self.tasks[0]])

    #symtest-us10-15: testing the sorting by name
    def testSortByName(self):
        result = self.task.search_tasks(sort_by = "name")
        self.assertEqual(result, [self.tasks[2], self.tasks[0], self.tasks[1]])

    #symtest-us10-16: testing the sorting by deadline and hours
    def testSortByDeadlineAndHours(self):
        result = self.task.search_tasks(sort_by = "deadline")
        self.assertEqual(result, [self.tasks[0], self.tasks[2], self.tasks[1]])
        result = self.task.search_tasks(sort_by = "estimated_hours", descending = True)
        self.assertEqual(result, [self.tasks[1], self.tasks[0], self.tasks[2]])

if __name__ == "__main__":
    unittest.main()