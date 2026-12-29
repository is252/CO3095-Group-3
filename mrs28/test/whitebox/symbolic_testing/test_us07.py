import unittest
from source.task import Task

class TestUS07Symbolic(unittest.TestCase):
    def setUp(self):
        self.projects = [{"project_id": 1, "name": "Software Project", "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        self.task = Task(projects = self.projects)

    #symtest-us07-01: testing an invalid project ID
    def testInvalidProjectID(self):
        with self.assertRaises(ValueError):
            self.task.create_task(True, "Design System", "Design the system", "High", "20/12/2026", 8, ["Python"], [])

    #symtest-us07-02: testing a project that doesn't exist
    def testNonExistentProject(self):
        self.projects[0]["status"] = "Archived"
        with self.assertRaises(ValueError):
            self.task.create_task(99, "Design System", "Design the system", "High", "20/12/2026", 8, ["Python"], [])

    #symtest-us07-03: testing an archived project
    def testArchivedProject(self):
        self.projects[0]["status"] = "Archived"
        with self.assertRaises(ValueError):
            self.task.create_task(1, "Design System", "Design the system", "High", "20/12/2026", 8, ["Python"], [])

    #symtest-us07-04: testing an invalid name type
    def testInvalidNameType(self):
        with self.assertRaises(ValueError):
            self.task.create_task(1, 123, "Design the system", "High", "20/12/2026", 8, ["Python"], [])

    #symtest-us07-05: testing an invalid name length
    def testInvalidNameLength(self):
        with self.assertRaises(ValueError):
            self.task.create_task(1, "AB", "Design the system", "High", "20/12/2026", 8, ["Python"], [])

    #symtest-us07-06: testing an invalid description length
    def testInvalidDescriptionLength(self):
        with self.assertRaises(ValueError):
            self.task.create_task(1, "Design System", "", "High", "20/12/2026", 8, ["Python"], [])

    #symtest-us07-07: testing a task with a duplicate name
    def testDuplicateTaskName(self):
        self.task.create_task(1, "Design System", "Design the system", "High", "20/12/2026", 8, ["Python"], [])
        with self.assertRaises(ValueError):
            self.task.create_task(1, "design system", "Another description", "Medium", "21/12/2026", 5, ["Python"], [])
        self.assertEqual(len(self.task.tasks), 1)

    #symtest-us07-08: testing an invalid priority
    def testInvalidPriority(self):
        with self.assertRaises(ValueError):
            self.task.create_task(1, "Design System", "Design the system", "Urgent", "20/12/2026", 8, ["Python"], [])

    #symtest-us07-09: testing an invalid deadline format
    def testInvalidDeadlineFormat(self):
        with self.assertRaises(ValueError):
            self.task.create_task(1, "Design System", "Design the system", "High", "206-12-20", 8, ["Python"], [])

    #symtest-us07-10: testing a deadline out of the project dates
    def testDeadlineOutsideProjectDates(self):
        with self.assertRaises(ValueError):
            self.task.create_task(1, "Design System", "Design the system", "High", "30/12/2026", 8, ["Python"], [])

    #symtest-us07-11: testing an invalid estimated hours
    def testInvalidEstimatedHours(self):
        with self.assertRaises(ValueError):
            self.task.create_task(1, "Design System", "Design the system", "High", "20/12/2026", 0, ["Python"], [])

    #symtest-us07-12: testing a non finite estimated hours value
    def testNonFiniteEstimatedHours(self):
        with self.assertRaises(ValueError):
            self.task.create_task(1, "Design System", "Design the system", "High", "20/12/2026", float("nan"), ["Python"], [])

    #symtest-us07-13: testing an invalid required skill
    def testInvalidRequiredSkill(self):
        with self.assertRaises(ValueError):
            self.task.create_task(1, "Design System", "Design the system", "High", "20/12/2026", 8, [""], [])

    #symtest-us07-14: testing when the dependency doesn't exist
    def testNonExistentDependency(self):
        with self.assertRaises(ValueError):
            self.task.create_task(1, "Design System", "Design the system", "High", "20/12/2026", 8, ["Python"], [99])

    #symtest-us07-15: testing a successful task creation
    def testSuccessfulTaskCreation(self):
        result = self.task.create_task(1, "Design System", "Design the system", "High", "20/12/2026", 8, [], [])
        self.assertEqual(result["task_id"], 1)
        self.assertEqual(result["project_id"], 1)
        self.assertEqual(result["name"], "Design System")
        self.assertEqual(result["description"], "Design the system")
        self.assertEqual(result["priority"], "High")
        self.assertEqual(result["deadline"], "20/12/2026")
        self.assertEqual(result["estimated_hours"], 8)
        self.assertEqual(result["required_skills"], [])
        self.assertEqual(result["dependencies"], [])
        self.assertEqual(result["status"], "To Do")
        self.assertEqual(result["assigned_member"], None)
        self.assertEqual(result["subtasks"], [])
        self.assertEqual(len(self.task.tasks), 1)
        self.assertEqual(self.task.tasks[0], result)

    #symtest-us07-16: tetsing the successful creation with dependencies
    def testSuccessfulTaskWithDependencies(self):
        self.task.create_task(1, "Design System", "Design the system", "High", "20/12/2026", 8, ["Python"], [])
        result = self.task.create_task(1, "Implement System", "Implement the system", "Medium", "25/12/2026", 10, ["Python", "SQL"], [1])
        self.assertEqual(result["task_id"], 2)
        self.assertEqual(result["project_id"], 1)
        self.assertEqual(result["name"], "Implement System")
        self.assertEqual(result["description"], "Implement the system")
        self.assertEqual(result["priority"], "Medium")
        self.assertEqual(result["deadline"], "25/12/2026")
        self.assertEqual(result["estimated_hours"], 10)
        self.assertEqual(result["required_skills"], ["Python", "SQL"])
        self.assertEqual(result["dependencies"], [1])
        self.assertEqual(result["status"], "To Do")
        self.assertEqual(result["assigned_member"], None)
        self.assertEqual(result["subtasks"], [])
        self.assertEqual(len(self.task.tasks), 2)
        self.assertEqual(self.task.tasks[1], result)

if __name__ == "__main__":
    unittest.main()