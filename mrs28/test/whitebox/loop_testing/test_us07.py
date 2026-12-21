import unittest
from collections import abc

from click import argument

from source.task import Task

class TestUS07(unittest.TestCase):
    def makeProjects(self, count):
        return [
            {
                "project_id": i,
                "name": f"Project {i}",
                "start_date": "07/12/2026",
                "end_date": "29/12/2026",
                "status": "Active"
            }
            for i in range(1, count + 1)
        ]

    def makeTasks(self, count):
        return [
            {
                "task_id": i,
                "project_id": 1,
                "name": f"Task {i}"
            }
            for i in range(1, count + 1)
        ]

    def createTask(self, task, **changes):
        arguments = {
            "project_id": 1,
            "name": "New Task",
            "description": "Implement functionality",
            "priority": "High",
            "deadline": "20/12/2026",
            "estimated_hours": 8,
            "required_skills": ["Python"],
            "dependencies": []
        }
        arguments.update(changes)
        return task.create_task(**arguments)

    #LT07-01
    def testZeroProjects(self):
        task = Task(projects = [])
        with self.assertRaises(ValueError):
            self.createTask(task)

    #LT07-02
    def testOneProject(self):
        task = Task(projects = self.makeProjects(1))
        result = self.createTask(task)
        self.assertEqual(result["project_id"], 1)

    #LT07-03
    def testTwoProjects(self):
        task = Task(projects = self.makeProjects(2))
        result = self.createTask(task, project_id = 2)
        self.assertEqual(result["project_id"], 2)

    #LT07-04
    def testFiveProjects(self):
        task = Task(projects = self.makeProjects(5))
        result = self.createTask(task, project_id = 5)
        self.assertEqual(result["project_id"], 5)

    #LT07-05
    def testProjectNotFound(self):
        task = Task(projects = self.makeProjects(5))
        with self.assertRaises(ValueError):
            self.createTask(task, project_id = 99)

    #LT07-06
    def testZeroTasks(self):
        task =Task(tasks = [], projects = self.makeProjects(1))
        result = self.createTask(task)
        self.assertEqual(result["task_id"], 1)

    #LT07-07
    def testOneTask(self):
        task = Task(tasks = self.makeTasks(1), projects = self.makeProjects(1))
        result = self.createTask(task)
        self.assertEqual(result["task_id"], 2)

    #LT07-08
    def testTwoTasks(self):
        task = Task(tasks = self.makeTasks(2), projects = self.makeProjects(1))
        result = self.createTask(task)
        self.assertEqual(result["task_id"], 3)

    #LT07-09
    def testFiveTasks(self):
        task = Task(tasks = self.makeTasks(5), projects = self.makeProjects(1))
        result = self.createTask(task)
        self.assertEqual(result["task_id"], 6)

    #LT07-10
    def testDuplicateFirstTask(self):
        task = Task(tasks = self.makeTasks(5), projects = self.makeProjects(1))
        with self.assertRaises(ValueError):
            self.createTask(task, name = "Task 1")

    #LT07-11
    def testDuplicateLastTask(self):
        task = Task(tasks = self.makeTasks(5), projects = self.makeProjects(1))
        with self.assertRaises(ValueError):
            self.createTask(task, name = "Task 5")

    #LT08-12
    def testZeroSkills(self):
        task = Task(projects =self.makeProjects(1))
        result = self.createTask(task, required_skills = [])
        self.assertEqual(result["required_skills"], [])

    #LT07-13
    def testOneSkill(self):
        task = Task(projects = self.makeProjects(1))
        result = self.createTask(task, required_skills = [" Python "])
        self.assertEqual(result["required_skills"], ["Python"])

    #LT07-14
    def testTwoSkills(self):
        task = Task(projects = self.makeProjects(1))
        result = self.createTask(task, required_skills = ["Python", "Testing"])
        self.assertEqual(result["required_skills"], ["Python", "Testing"])

    #LT07-15
    def testFiveSkills(self):
        task = Task(projects = self.makeProjects(1))
        skills = ["Python", "Testing", "Git", "Design", "Documentation"]
        result = self.createTask(task, required_skills = skills)
        self.assertEqual(result["required_skills"], skills)

    #LT07-16
    def testInvalidFirstSkill(self):
        task = Task(projects = self.makeProjects(1))
        with self.assertRaises(ValueError):
            self.createTask(task, required_skills = ["", "Python", "Git"])

    #LT07-17
    def testInvalidLastSkill(self):
        task = Task(projects = self.makeProjects(1))
        with self.assertRaises(ValueError):
            self.createTask(task, required_skills = ["Python", "Git", ""])

    #LT07-18: skipping the outer loop
    def testZeroDependencies(self):
        task = Task(projects = self.makeProjects(1))
        result = self.createTask(task, dependencies = [])
        self.assertEqual(result["dependencies"], [])

    #LT07-19
    def testDependencyZeroTasks(self):
        task = Task(tasks= [], projects = self.makeProjects(1))
        with self.assertRaises(ValueError):
            self.createTask(task, dependencies = [1])

    #LT07-20: one inner iteration
    def testDependencyOneTask(self):
        task = Task(tasks = self.makeTasks(1), projects = self.makeProjects(1))
        result = self.createTask(task, dependencies = [1])
        self.assertEqual(result["dependencies"], [1])

    #LT07-21: two inner iterations
    def testDependencyTwoTasks(self):
        task = Task(tasks = self.makeTasks(2), projects = self.makeProjects(1))
        result = self.createTask(task, dependencies = [2])
        self.assertEqual(result["dependencies"], [2])

    #LT07-22: five inner iterations
    def testDependencyFiveTasks(self):
        task = Task(tasks = self.makeTasks(5), projects = self.makeProjects(1))
        result = self.createTask(task, dependencies = [5])
        self.assertEqual(result["dependencies"], [5])

    #LT07-23: two outer iterations
    def testTwoDependencies(self):
        task = Task(tasks = self.makeTasks(5), projects = self.makeProjects(1))
        result = self.createTask(task, dependencies = [1, 2])
        self.assertEqual(result["dependencies"], [1, 2])

    #LT07-24: five outer iterations
    def testFiveDependencies(self):
        task = Task(tasks = self.makeTasks(5), projects = self.makeProjects(1))
        result = self.createTask(task, dependencies = [1, 2, 3, 4, 5])
        self.assertEqual(result["dependencies"], [1, 2, 3, 4, 5])

    #LT07-25
    def testDuplicateDependency(self):
        task = Task(tasks = self.makeTasks(5), projects = self.makeProjects(1))
        with self.assertRaises(ValueError):
            self.createTask(task, dependencies = [1, 1])

    #LT07-26
    def testMissingFinalDependency(self):
        task = Task(tasks = self.makeTasks(5), projects = self.makeProjects(1))
        with self.assertRaises(ValueError):
            self.createTask(task, dependencies = [1, 2, 99])

    #LT07-27
    def testUnorderedTaskIDs(self):
        task = Task(tasks = self.makeTasks(5), projects = self.makeProjects(1))
        task.tasks.reverse()
        result = self.createTask(task)
        self.assertEqual(result["task_id"], 6)

if __name__ == "__main__":
    unittest.main()