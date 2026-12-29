import unittest
from source.task import Task

class TestUS07(unittest.TestCase):
    #the existing projects used when testing the task creation
    #the second project is inactive so that its validation statement can also be tested
    projects = [
        {
            "project_id": 1,
            "name": "Software Project",
            "budget": 5000,
            "start_date": "07/12/2026",
            "end_date": "29/12/2026",
            "priority": "High",
            "status": "Active"
        },
        {
            "project_id": 2,
            "name": "Archived Project",
            "budget": 3000,
            "start_date": "07/12/2026",
            "end_date": "29/12/2026",
            "priority": "Medium",
            "status": "Archived"
        }
    ]

    #using an existing task for duplcate and dependency checks
    existing_task = {
        "task_id": 1,
        "project_id": 1,
        "name": "Develop Login",
        "description": "Implement authentication",
        "priority": "High",
        "deadline": "20/12/2026",
        "estimated_hours": 8,
        "required_skills": ["Python"],
        "dependencies": [],
        "status": "To Do",
        "assigned_member": None
    }

    #ST07-01: creating a valid task with an existsing dependency
    #this also executes the task ID generation statement
    def testValidTask(self):
        task = Task(tasks = [self.existing_task.copy()], projects = self.projects)
        result = task.create_task(1, "Write Tests", "Test the application", "High", "25/12/2026", 5, ["Python"], [1])
        self.assertEqual(result["task_id"], 2)
        self.assertEqual(result["dependencies"], [1])
        self.assertEqual(result["status"], "To Do")
        self.assertEqual(result["assigned_member"], None)
        self.assertEqual(len(task.tasks), 2)

    #ST07-02: executing the invalid project ID error
    def testInvalidProjectID(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(0, "Write Tests", "Test the application", "High", "25/12/2026", 5, ["Python"], [])

    #ST07-03: checking that the project has to exist
    def testProjectNotFound(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(99, "Write Tests", "Test the application", "High", "25/12/2026", 5, ["Python"], [])

    #ST07-04: checking that tasks can't be added to inactive projects
    def testInactiveProject(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(2, "Write Tests", "Test the application", "High", "25/12/2026", 5, ["Python"], [])

    #ST07-05: executing the error for a task name that isnt in a text format
    def testInvalidNameType(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, 123, "Test the application", "High", "25/12/2026", 5, ["Python"], [])

    #ST07-06: executing the name length error
    def testInvalidNameLength(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "AB", "Test the application", "High", "25/12/2026", 5, ["Python"], [])

    #ST07-07: checking that the description has to be in a text format
    def testInvalidDescriptionType(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", 123, "High", "25/12/2026", 5, ["Python"], [])

    #ST07-08: executing the description length validation error
    def testInvalidDescriptionLength(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", "", "High", "25/12/2026", 5, ["Python"], [])

    #ST07-09: attempting to create a task with an existing name
    def testDuplicateTask(self):
        task = Task(tasks = [self.existing_task.copy()], projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Test the application", "High", "25/12/2026", 5, ["Python"], [])

    #ST07-10: executing the invalid priority error
    def testInvalidPriority(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", "Test the application", "Urgent", "25/12/2026", 5, ["Python"], [])

    #ST07-11: executing the deadline format validation and its exception handling statement
    def testInvalidDeadlineFormat(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", "Test the application", "High", "9/12/2026", 5, ["Python"], [])

    #ST07-12: checkng that the deadline is not before the project starts
    def testDeadlineBeforeProject(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", "Test the application", "High", "06/12/2026", 5, ["Python"], [])

    #ST07-13: checking that the deadline is not after the project ends
    def testDeadlineAfterProject(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", "Test the application", "High", "30/12/2026", 5, ["Python"], [])

    #ST07-14: executing the error for the boolean estomated hours
    def testBooleanHours(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", "Test the application", "High", "25/12/2026", True, ["Python"], [])

    #ST07-15: checking that the estimated hours must be numeric
    def testInvalidHoursType(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", "Test the application", "High", "25/12/2026", "five", ["Python"], [])

    #ST07-16: executing the estimated hours range error
    def testInvalidHoursRange(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", "Test the application", "High", "25/12/2026", 0, ["Python"], [])

    #ST07-17: use NaN to execute the finite hours check
    def testNonFiniteHours(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", "Test the application", "High", "25/12/2026", float("nan"), ["Python"], [])

    #ST07-18: checking that the required skills must be a list
    def testInvalidSkillsType(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", "Test the application", "High", "25/12/2026", 5, "Python", [])

    #ST07-19: executing the error for an empty required skill
    def testInvalidSkills(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", "Test the application", "High", "25/12/2026", 5, [""], [])

    #ST07-20: checking that dependencies have to be provided as a list
    def testInvalidDependenciesType(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", "Test the application", "High", "25/12/2026", 5, ["Python"], "1")

    #ST07-21: executing the invalid dependency ID error
    def testInvalidDependencyID(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", "Test the application", "High", "25/12/2026", 5, ["Python"], [0])

    #ST07-22: checking that the same dependency can't be added twice
    def testDuplicateDependency(self):
        task = Task(tasks = [self.existing_task.copy()], projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", "Test the application", "High", "25/12/2026", 5, ["Python"], [1, 1])

    #ST07-23: executing the error for a dependency that doesn't exist
    def testDependencyNotFound(self):
        task = Task(tasks = [self.existing_task.copy()], projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", "Test the application", "High", "25/12/2026", 5, ["Python"], [99])

if __name__ == "__main_":
    unittest.main()