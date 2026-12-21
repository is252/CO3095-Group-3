import unittest
from source.task import Task

class TestUS07(unittest.TestCase):
    #three projects used to test different project conditions
    projects = [
        {
            "project_id": 1,
            "name": "Software Project",
            "start_date": "07/12/2026",
            "end_date": "29/12/2026",
            "status": "Active"
        },
        {
            "project_id": 2,
            "name": "Archived Project",
            "start_date": "07/12/2026",
            "end_date": "29/12/2026",
            "status": "Archived"
        },
        {
            "project_id": 3,
            "name": "Website Project",
            "start_date": "07/12/2026",
            "end_date": "29/12/2026",
            "status": "Active"
        }
    ]
    #an existing task which belongs to the first project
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
    #a task that belongs to a different project
    other_task = {
        "task_id": 2,
        "project_id": 3,
        "name": "Develop Login",
        "description": "Implement website login",
        "priority": "Medium",
        "deadline": "25/12/2026",
        "estimated_hours": 5,
        "required_skills": ["Python"],
        "dependencies": [],
        "status": "To Do",
        "assigned_member": None
    }

    #BT07-01: creating the first task without entering existing task loops
    def testEmptyTaskList(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Write Tests", "Test the application", "High", "25/12/2026", 5, ["Python"], [])
        self.assertEqual(result["task_id"], 1)
        self.assertEqual(len(task.tasks), 1)

    #BT07-02: find a valid dependency in the same project
    def testValidDependency(self):
        task = Task(tasks = [self.existing_task.copy()], projects = self.projects)
        result = task.create_task(1, "Write Tests", "Test the application", "High", "25/12/2026", 5, ["Python"], [1])
        self.assertEqual(result["dependencies"], [1])
        self.assertEqual(result["task_id"], 2)

    #BT07-03: excercise the invalid project ID branch
    def testInvalidProjectID(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(0, "Write Tests", "Test the application", "High", "25/12/2026", 5, ["Python"], [])

    #BT07-04: search all the projects without finding a match
    def testProjectNotFound(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(99, "Write Tests", "Test the application", "High", "25/12/2026", 5, ["Python"], [])

    #BT07-05: find a project but reject it because it is inactive
    def testInactiveProject(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(2, "Write Tests", "Test the application", "High", "25/12/2026", 5, ["Python"], [])

    #BT07-06: exercise the branch that rejects non text names
    def testInvalidNameType(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, 123, "Test the application", "High", "25/12/2026", 5, ["Python"], [])

    #BT07-07: exercise the invalid name length branch
    def testInvalidNameLength(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "AB", "Test the application", "High", "25/12/2026", 5, ["Python"], [])

    #BT07-08: exercise the branch that rejects non text descriptions
    def testInvalidDescriptionType(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", 123, "High", "25/12/2026", 5, ["Python"], [])

    #BT07-09: exercise the invalid description length branch
    def testInvalidDescriptionLength(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", "", "High", "25/12/2026", 5, ["Python"], [])

    #BT07-10: find a duplicate task in the same project
    def testDuplicateTask(self):
        task = Task(tasks = [self.existing_task.copy()], projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Test the application", "High", "25/12/2026", 5, ["Python"], [])

    #BT07-11: allowing the same task name in a different projects. the duplicate decision should be false
    def testSameNameDifferentProject(self):
        task = Task(tasks = [self.other_task.copy()], projects = self.projects)
        result = task.create_task(1, "Develop Login", "Implement authentication", "High", "25/12/2026", 5, ["Python"], [])
        self.assertEqual(result["project_id"], 1)
        self.assertEqual(result["task_id"], 3)

    #BT07-12: exercise the invalid priority branch
    def testInvalidPriority(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", "Test the application", "Urgent", "25/12/2026", 5, ["Python"], [])

    #BT07-13: exercise the invalid deadline format branch
    def testInvalidDeadlineFormat(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", "Test the application", "High", "20261225", 5, ["Python"], [])

    #BT07-14: take the branch where the deadline is too early
    def testDeadlineBeforeProject(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", "Test the application", "High", "06/12/2026", 5, ["Python"], [])

    #BT07-15: take the brach where the deadline is too late
    def testDeadlineAfterProject(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", "Test the application", "High", "30/12/2026", 5, ["Python"], [])

    #BT07-16: exercise the branch that rejects boolean hours
    def testBooleanHours(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", "Test the application", "High", "25/12/2026", True, ["Python"], [])

    #BT07-17: exercise the branch for non numeric hours
    def testInvalidHoursType(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", "Test the application", "High", "25/12/2026", "five", ["Python"], [])

    #BT07-18: exercise the invalid esitmated hours range ranch
    def testInvalidHoursRange(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", "Test the application", "High", "25/12/2026", 0, ["Python"], [])

    #BT07-19: use NaN to reach the non finite hours branch
    def testNonFiniteHours(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", "Test the application", "High", "206-12-25", float("nan"), ["Python"], [])

    #BT07-20: exercise the branch that rejects non list skills
    def testInvalidSkillsType(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", "Test the application", "High", "25/12/2026", 5, "Python", [])

    #BT07-21: enter the skills and reject and empty skill
    def testInvalidSkill(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", "Test the application", "High", "25/12/2026", 5, [""], [])

    #BT07-22: skip the skills loop by providing an empty list
    def testEmptySkills(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Write Tests", "Test the application", "High", "25/12/2026", 5, [], [])
        self.assertEqual(result["required_skills"], [])

    #BT07-23: exercise the branch that rejects non list dependencies
    def testInvalidDependencies(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", "Test the application", "High", "25/12/2026", 5, ["Python"], "1")

    #BT07-24: enter the dependency loop and reject an invalid ID
    def testInvalidDependencyID(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", "Test the application", "High", "25/12/2026", 5, ["Python"], [0])

    #BT07-25: exercise the branch where a dependency is repeated
    def testDuplicateDependency(self):
        task = Task(tasks = [self.existing_task.copy()], projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", "Test the application", "High", "25/12/2026", 5, ["Python"], [1, 1])

    #BT07-26: searching the existing tasks without finding the dependency
    def testDependencyNotFound(self):
        task = Task(tasks = [self.existing_task.copy()], projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", "Test the application", "High", "25/12/2026", 5, ["Python"], [99])

    #BT07-27: finding the dependency ID but reject its project
    def testDependencyDifferentProject(self):
        task = Task(tasks = [self.existing_task.copy()], projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Write Tests", "Test the application", "High", "25/12/2026", 5, ["Python"], [2])

    #BT07-28: using unordered IDs to exercise both outcomes of the comparison used when generating a new task ID
    def testUnorderedTaskIDs(self):
        task = Task(tasks = [self.other_task.copy(), self.existing_task.copy()], projects = self.projects)
        result = task.create_task(1, "Write Tests", "Test the application", "High", "25/12/2026", 5, ["Python"], [])
        self.assertEqual(result["task_id"], 3)

if __name__ == "__main__":
    unittest.main()