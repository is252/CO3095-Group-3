import unittest
from unittest import result

from source.task import Task

class TestUS07CategoryPartition(unittest.TestCase):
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
            "priority": "Low",
            "status": "Archived"
        },
        {
            "project_id": 3,
            "name": "Other Project",
            "start_date": "07/12/2026",
            "end_date": "29/12/2026",
            "status": "Active"
        }
    ]

    existing_tasks = [
        {
            "task_id": 1,
            "project_id": 1,
            "name": "Design Login"
        },
        {
            "task_id": 2,
            "project_id": 1,
            "name": "Prepare Database"
        },
        {
            "task_id": 3,
            "project_id": 3,
            "name": "Other Task"
        }
    ]

    #Test Case 1: nonexistent project
    def testNonexistentProject(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(99, "Develop Login", "Implement authentication", "High", "20/12/2026", 8, ["Python"], [])

    #Test Case 2: invalid project ID
    def testInvalidProjectID(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(0, "Develop Login", "Implement authentication", "High", "20/12/2026", 8, ["Python"], [])

    #Test Case 3: Inactive Project
    def testInactiveProject(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(2, "Develop Login", "Implement authentication", "High", "20/12/2026", 8, ["Python"], [])

    #Test case 4: invalid name length
    def testInvalidNameLength(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "AB", "Implement authentication", "High", "20/12/2026", 8, ["Python"], [])

    #Test case 5: duplicate the name
    def testDuplicateName(self):
        task = Task(projects = self.projects, tasks = self.existing_tasks.copy())
        with self.assertRaises(ValueError):
            task.create_task(1, "Design Login", "Implement authentication", "High", "20/12/2026", 8, ["Python"], [])

    #Test Case 6: Incorrect name Type
    def testIncorrectNameType(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, 123, "Implement authentication", "High", "20/12/2026", 8, ["Python"], [])

    #Test Case 7: Invalid description length
    def testInvalidDescriptionLength(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "", "High", "20/12/2026", 8, ["Python"], [])

    #Test case 8: Incorrect Description type
    def testIncorrectDescriptionType(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", 123, "High", "20/12/2026", 8, ["Python"], [])
    #Test case 9: medium priority
    def testMediumPriority(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "Implement authentication", "Medium", "20/12/2026", 8, ["Python"], [])
        self.assertEqual(result["priority"], "Medium")

    #Test case 10: low priority
    def testLowPriority(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "Implement authentication", "Low", "20/12/2026", 8, ["Python"], [])
        self.assertEqual(result["priority"], "Low")

    #Test case 11: invalid priority
    def testInvalidPriority(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication", "Urgent", "20/12/2026", 8, ["Python"], [])

    #Test case 12: deadline equal to project start
    def testDeadlineEqualStart(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "Implement authentication", "High", "07/12/2026", 8, ["Python"], [])
        self.assertEqual(result["deadline"], "07/12/2026")

    #Test case 13: deadline equal to project end
    def testDeadlineEqualEnd(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "Implement authentication", "High", "29/12/2026", 8, ["Python"], [])
        self.assertEqual(result["deadline"], "29/12/2026")

    #Test case 14: deadline outside the project dates
    def testDeadlineOutsideProjectDate(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication", "High", "30/12/2026", 8, ["Python"], [])

    #test case 15: invalid date format
    def testInvalidDateFormat(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication", "High", "2026-12-07", 8, ["Python"], [])

    #test case 16: estimated hours outsie the permitted range
    def testHoursOutsideRange(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication", "High", "20/12/2026", 1001, ["Python"], [])

    #Test case 17: wrong hours type
    def testIncorrectHoursType(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication", "High", "20/12/2026", "eight", ["Python"], [])

    #Test case 18: non finited hours
    def testNonFiniteHours(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication", "High", "20/12/2026", float("nan"), ["Python"], [])

    #Test case 19: empty skills
    def testEmptySkills(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "Implement authentication", "High", "20/12/2026", 8, [], [])
        self.assertEqual(result["required_skills"], [])

    #Test case 20: incorrect skills type
    def testIncorrectSkills(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication", "High", "20/12/2026", 8, "Python", [])

    #Test case 21: Invalid skill
    def testInvalidSkill(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication", "High", "20/12/2026", 8, [""], [])

    #Test case 22: one valid dependency
    def testOneValidDependency(self):
        task = Task(projects = self.projects, tasks = self.existing_tasks.copy())
        result = task.create_task(1, "Develop Login", "Implement authentication", "High", "20/12/2026", 8, ["Python"], [1])
        self.assertEqual(result["dependencies"], [1])

    #catpart-us07-23: multiple valid dependencies
    def testMultipleValidDependencies(self):
        task = Task(projects = self.projects, tasks = self.existing_tasks.copy())
        result = task.create_task(1, "Develop Login", "Implement authentication", "High", "20/12/2026", 8, ["Python"], [1, 2])
        self.assertEqual(result["dependencies"], [1, 2])

    #catpart-us07-24: a nonexistent dependency
    def testNonexistentDependency(self):
        task = Task(projects = self.projects, tasks = self.existing_tasks.copy())
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication", "High", "20/12/2026", 8, ["Python"], [99])

    #catpart-us07-25: a duplicate dependency
    def testDuplicateDependency(self):
        task = Task(projects = self.projects, tasks = self.existing_tasks.copy())
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication", "High", "20/12/2026", 8, ["Python"], [1, 1])

    #catpart-us07-26: an invalid dependency ID
    def testInvalidDependencyID(self):
        task = Task(projects = self.projects, tasks = self.existing_tasks.copy())
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication", "High", "20/12/2026", 8, ["Python"], [-1])

    #catpart-us07-27: an incorrect dependency type
    def testIncorrectDependenciesType(self):
        task = Task(projects = self.projects, tasks = self.existing_tasks.copy())
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication", "High", "20/12/2026", 8, ["Python"], "1")

    #catpart-us07-28: testing the dependency from another project
    def testDependencyFromAnotherProject(self):
        task = Task(projects = self.projects, tasks = self.existing_tasks.copy())
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication", "High", "20/12/2026", 8, ["Python"], [3])

    #catpart-us07-29: a valid task creation
    def testValidTaskCreation(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "Implement authentication", "High", "20/12/2026", 8, ["Python"], [])
        self.assertEqual(result["task_id"], 1)
        self.assertEqual(result["project_id"], 1)
        self.assertEqual(result["name"], "Develop Login")
        self.assertEqual(result["description"], "Implement authentication")
        self.assertEqual(result["priority"], "High")
        self.assertEqual(result["deadline"], "20/12/2026")
        self.assertEqual(result["estimated_hours"], 8)
        self.assertEqual(result["dependencies"], [])
        self.assertEqual(result["status"], "To Do")
        self.assertIsNone(result["assigned_member"])
        self.assertEqual(result["subtasks"], [])
        self.assertEqual(len(task.tasks), 1)

if __name__ == "__main__":
    unittest.main()
