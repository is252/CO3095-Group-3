import unittest
from source.task import Task

class TestUS07(unittest.TestCase):
    #a predefined project record for the testing
    projects = [
        {
            "project_id": 1,
            "name": "Software Project",
            "budget": 5000,
            "start_date": "2026-12-07",
            "end_date": "2026-12-29",
            "priority": "High",
            "status": "Active"
        }
    ]

    #EP07-01
    def testValidTask(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "Implement authentication", "High", "2026-12-20", 8, ["Python"], [])
        self.assertEqual(result["name"], "Develop Login")
        self.assertEqual(result["status"], "To Do")
        self.assertEqual(result["task_id"], 1)
        self.assertEqual(len(task.tasks), 1)

    #EP07-02
    def testNonexistentProject(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(99, "Develop Login", "Implement authentication", "High", "2026-12-20", 8, ["Python"], [])


    #EP07-03
    def testInvalidProjectID(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(-1, "Develop Login", "Implement authentication", "High", "2026-12-20", 8, ["Python"], [])

    #EP07-04
    def testEmptyName(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "", "Implement authentication", "High", "2026-12-20", 8, ["Python"], [])

    #EP07-05
    def testInvalidNameType(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, 123, "Implement authentication", "High", "2026-12-20", 8, ["Python"], [])

    #EP07-06
    def testEmptyDescription(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "", "High", "2026-12-29", 8, ["Python"], [])

    #EP07-07
    def testInvalidPriorityType(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication", "Urgent", "2026-12-20", 8, ["Python"], [])

    #EP07-08
    def testInvalidDeadlineFormat(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication", "High", "20/12/2026", 8, ["Python"], [])

    #EP07-09
    def testDeadlineBeforeProject(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication", "High", "2026-12-01", 8, ["Python"], [])

    #EP07-10
    def testDeadlineAfterProject(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication", "High", "2027-01-01", 8, ["Python"], [])

    #EP07-11
    def testNegativeHours(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication", "High", "2026-12-20", -5, ["Python"], [])

    #EP07-12
    def testExcessiveHours(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication", "High", "2026-12-20", 2000, ["Python"], [])

    #EP07-13
    def testInvalidHoursType(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication", "High", "2026-12-20", "abc", ["Python"], [])

    #EP07-14
    def testInvalidSkillsType(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication", "High", "2026-12-20", 8, "Python", [])

    #EP07-15
    def testInvalidDependency(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication", "High", "2026-12-20", 8, ["Python"], [99])

    #EP07-16
    def testValidDependency(self):
        task = Task(projects = self.projects)
        task.create_task(1, "Develop Login", "Implement authentication", "High", "2026-12-20", 8, ["Python"], [])
        result = task.create_task(1, "Test Login", "Test authentication", "Medium", "2026-12-25", 5, ["Testing"], [1])
        self.assertEqual(result["dependencies"], [1])
        self.assertEqual(result["task_id"], 2)

if __name__ == "__main__":
    unittest.main()