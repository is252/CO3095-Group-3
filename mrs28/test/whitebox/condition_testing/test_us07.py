import unittest

from click import argument

from source.task import Task

class TestUS07(unittest.TestCase):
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
            "name": "Second Project",
            "start_date": "07/12/2026",
            "end_date": "29/12/2026",
            "status": "Active"
        },
        {
            "project_id": 3,
            "name": "Archived Project",
            "start_date": "07/12/2026",
            "end_date": "29/12/2026",
            "status": "Archived"
        }
    ]

    def createTask(self, task, **changes):
        arguments = {
            "project_id": 1,
        "name": "Develop Login",
        "description": "Implement authentication",
        "priority": "High",
        "deadline": "20/12/2026",
        "estimated_hours": 8,
        "required_skills":["Python"],
        "dependencies":[]
        }
        arguments.update(changes)
        return task.create_task(**arguments)

    #CT07-01: valid conditions
    def testValidTask(self):
        task = Task(projects = self.projects)
        result = self.createTask(task)
        self.assertEqual(result["task_id"], 1)
        self.assertEqual(result["name"], "Develop Login")
        self.assertEqual(result["status"], "To Do")

    #CT07-02: condition 1 true
    def testProjectIDNotInteger(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            self.createTask(task, project_id = "1")

    #CT07-03: condition 2 true
    def testProjectIDZero(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            self.createTask(task, project_id = 0)

    #CT03-04: condition 3 false and condition 4 true
    def testProjectNotFound(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            self.createTask(task, project_id = 99)

    #CT07-05: condition 5 true
    def testInactiveProject(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            self.createTask(task, project_id = 3)

    #CT07-06: condition 6 true
    def testNameNotText(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            self.createTask(task, name = 123)

    #CT07-07: condition 7 true
    def testShortName(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            self.createTask(task, name = "AB")

    #CT07-08: condition 8 true
    def testLongName(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            self.createTask(task, name = "A" * 101)

    #CT07-09: condition 9 true
    def testDescriptionNotText(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            self.createTask(task, description = 123)

    #CT07-10: condition 10 true
    def testEmptyDescription(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            self.createTask(task, description = "")

    #CT07-11: condition 11 true
    def testLongDescription(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            self.createTask(task, description = "A" * 501)

    #CT07-12: condition 12 true and condition 13 true
    def testDuplicateTask(self):
        task = Task(projects = self.projects)
        self.createTask(task)
        with self.assertRaises(ValueError):
            self.createTask(task, name = "develop login")

    #CT07-13: condition 12 true and condition 13 false
    def testDifferentTaskName(self):
        task =  Task(projects = self.projects)
        self.createTask(task)
        result = self.createTask(task, name = "Write tests")
        self.assertEqual(result["task_id"], 2)

    #CT07-14: cnodition 12 false
    def testSameNameDifferentProject(self):
        task = Task(projects = self.projects)
        self.createTask(task)
        result = self.createTask(task, project_id = 2)
        self.assertEqual(result["project_id"], 2)

    #CT07-15: condition 14 true
    def testInvalidPriority(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            self.createTask(task, priority = "Urgent")

    #CT07-16: condition 15 true
    def testNonCanonicalDeadline(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            self.createTask(task, deadline = "20261220")

    #CT07-17: condition 16 true
    def testDeadlineBeforeProject(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            self.createTask(task, deadline = "06/12/2026")

    #CT07-18: condition 17 true
    def testDeadlineAfterProject(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            self.createTask(task, deadline = "30/12/2026")

    #CT07-19: condition 18 true
    def testBooleanHours(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            self.createTask(task, estimated_hours = True)

    #CT07-20: condition 19 true
    def testNonNumericalHours(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            self.createTask(task, estimated_hours = "8")

    #CT07-21: condition 20 true
    def testZeroHours(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            self.createTask(task, estimated_hours = 0)

    #CT07-22: condition 21 true
    def testExcessiveHours(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            self.createTask(task, estimated_hours = 1001)

    #CT07-23: condition 22 true
    def testNonFiniteHours(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            self.createTask(task, estimated_hours = float("nan"))

    #CT07-24: condition 23 true
    def testSkillsNotList(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            self.createTask(task, required_skills = "Python")

    #CT07-25: condition 24 true
    def testSkillNotText(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            self.createTask(task, required_skills = [123])

    #CT07-26: condition 25 true
    def testEmptySkills(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            self.createTask(task, required_skills = [" "])

    #CT07-27: condition 26 true
    def testDependenciesNotList(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            self.createTask(task, dependencies = "1")

    #CT07-28: condition 27 true
    def testDependencyNotInteger(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            self.createTask(task, dependencies = ["1"])

    #CT07-29: condition 28 true
    def testDependencyIDZero(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            self.createTask(task, dependencies = [0])

    #CT07-30: condition 29 true
    def testDuplicateDependency(self):
        task = Task(projects = self.projects)
        self.createTask(task)
        with self.assertRaises(ValueError):
            self.createTask(task, name = "Write Tests", dependencies = [1, 1])

    #CT07-31: condition 30 false and condition 32 true
    def testMissingDependency(self):
        task = Task(projects = self.projects)
        self.createTask(task)
        with self.assertRaises(ValueError):
            self.createTask(task, name = "Write Tests", dependencies = [99])

    #CT07-32: condition 30 true and condition 31 false
    def testDependencyDifferentProject(self):
        task = Task(projects = self.projects)
        self.createTask(task, project_id = 2)
        with self.assertRaises(ValueError):
            self.createTask(task, name = "Write Tests", dependencies = [1])

    #CT07-33: condition 30 true, condition 31 true and condition 32 false
    def testValidDependency(self):
        task = Task(projects = self.projects)
        self.createTask(task)
        result = self.createTask(task, name = "Write Tests", dependencies = [1])
        self.assertEqual(result["dependencies"], [1])

    #CT07-34: condition 33 true and false
    def testTaskIDGeneration(self):
        task = Task(projects = self.projects)
        self.createTask(task, name = "First Task")
        self.createTask(task, name = "Second Task")
        task.tasks.reverse()
        result = self.createTask(task, name = "Third Task")
        self.assertEqual(result["task_id"], 3)

if __name__ == "__main__":
    unittest.main()