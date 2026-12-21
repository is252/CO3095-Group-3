import unittest
from source.task import Task

class TestUS07BVA(unittest.TestCase):

    projects = [
        {
            "project_id": 1,
            "name": "Software Project",
            "budget": 5000,
            "start_date": "07/12/2026",
            "end_date": "29/12/2026",
            "priority": "High",
            "status": "Active"
        }
    ]

    #the task name boundaries
    def testNameBelowMinimum(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(  1, "AB", "Implement authentication","High", "20/12/2026", 8, ["Python"], [])

    def testNameMinimum(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "ABC", "Implement authentication","High", "20/12/2026", 8, ["Python"], [])
        self.assertEqual(len(result["name"]), 3)

    def testNameAboveMinimum(self):
        task = Task(projects = self.projects)
        result = task.create_task(            1, "ABCD", "Implement authentication","High", "20/12/2026", 8, ["Python"], [])
        self.assertEqual(len(result["name"]), 4)

    def testNameBelowMaximum(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "A" * 99, "Implement authentication","High", "20/12/2026", 8, ["Python"], [])
        self.assertEqual(len(result["name"]), 99)

    def testNameMaximum(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "A" * 100, "Implement authentication","High", "20/12/2026", 8, ["Python"], [])
        self.assertEqual(len(result["name"]), 100)

    def testNameAboveMaximum(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "A" * 101, "Implement authentication","High", "20/12/2026", 8, ["Python"], [])

    def testNameLowValue(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "", "Implement authentication","High", "20/12/2026", 8, ["Python"], [])

    def testNameMiddleValue(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "A" * 43, "Implement authentication","High", "20/12/2026", 8, ["Python"], [])
        self.assertEqual(len(result["name"]), 43)

    def testNameHighValue(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "A" * 150, "Implement authentication","High", "20/12/2026", 8, ["Python"], [])

    #the description boundaries
    def testDescriptionBelowMinimum(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "","High", "20/12/2026", 8, ["Python"], [])

    def testDescriptionMinimum(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "A","High", "20/12/2026", 8, ["Python"], [])
        self.assertEqual(len(result["description"]), 1)

    def testDescriptionAboveMinimum(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "AB","High", "20/12/2026", 8, ["Python"], [])
        self.assertEqual(len(result["description"]), 2)

    def testDescriptionBelowMaximum(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "A" * 499,"High", "20/12/2026", 8, ["Python"], [])
        self.assertEqual(len(result["description"]), 499)

    def testDescriptionMaximum(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "A" * 500,"High", "20/12/2026", 8, ["Python"], [])
        self.assertEqual(len(result["description"]), 500)

    def testDescriptionAboveMaximum(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "A" * 501,"High", "20/12/2026", 8, ["Python"], [])

    def testDescriptionMiddleValue(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "A" * 240,"High", "20/12/2026", 8, ["Python"], [])
        self.assertEqual(len(result["description"]), 240)

    def testDescriptionHighValue(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "A" * 750,"High", "20/12/2026", 8, ["Python"], [])

    #the boundaries for the estimated hours
    def testHoursBelowMinimum(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication","High", "20/12/2026", -0.01, ["Python"], [])

    def testHoursZero(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication","High", "20/12/2026", 0, ["Python"], [])

    def testHoursAboveZero(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "Implement authentication","High", "20/12/2026", 0.01, ["Python"], [])
        self.assertEqual(result["estimated_hours"], 0.01)

    def testHoursBelowMaximum(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "Implement authentication","High", "20/12/2026", 999.99, ["Python"], [])
        self.assertEqual(result["estimated_hours"], 999.99)

    def testHoursMaximum(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "Implement authentication","High", "20/12/2026", 1000, ["Python"], [])
        self.assertEqual(result["estimated_hours"], 1000)

    def testHoursAboveMaximum(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication","High", "20/12/2026", 1000.01, ["Python"], [])

    def testHoursLowValue(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication","High", "20/12/2026", -50, ["Python"], [])

    def testHoursMiddleValue(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "Implement authentication","High", "20/12/2026", 420, ["Python"], [])
        self.assertEqual(result["estimated_hours"], 420)

    def testHoursHighValue(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication","High", "20/12/2026", 1500, ["Python"], [])

    #the dealine boundaries

    def testDeadlineBeforeStart(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication","High", "06/12/2026", 8, ["Python"], [])

    def testDeadlineAtStart(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "Implement authentication","High", "07/12/2026", 8, ["Python"], [])
        self.assertEqual(result["deadline"], "07/12/2026")

    def testDeadlineAfterStart(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "Implement authentication","High", "08/12/2026", 8, ["Python"], [])
        self.assertEqual(result["deadline"], "08/12/2026")

    def testDeadlineBeforeEnd(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "Implement authentication","High", "28/12/2026", 8, ["Python"], [])
        self.assertEqual(result["deadline"], "28/12/2026")

    def testDeadlineAtEnd(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "Implement authentication","High", "29/12/2026", 8, ["Python"], [])
        self.assertEqual(result["deadline"], "29/12/2026")

    def testDeadlineAfterEnd(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication","High", "30/12/2026", 8, ["Python"], [])

    def testDeadlineLowValue(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication","High", "20/11/2026", 8, ["Python"], [])

    def testDeadlineMiddleValue(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "Implement authentication","High", "17/12/2026", 8, ["Python"], [])
        self.assertEqual(result["deadline"], "17/12/2026")

    def testDeadlineHighValue(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication","High", "15/01/2027", 8, ["Python"], [])

    #the dependency list boundaries
    def testZeroDependencies(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "Implement authentication","High", "20/12/2026", 8, ["Python"], [])
        self.assertEqual(len(result["dependencies"]), 0)

    def testOneDependency(self):
        task = Task(projects = self.projects)
        task.create_task(1, "Develop Login", "Implement authentication","High", "20/12/2026", 8, ["Python"], [])
        result = task.create_task(1, "Test Login", "Test authentication","Medium", "25/12/2026", 5, ["Testing"], [1])
        self.assertEqual(len(result["dependencies"]), 1)

    def testTwoDependencies(self):
        task = Task(projects = self.projects)
        task.create_task(1, "Develop Login", "Implement authentication","High", "20/12/2026", 8, ["Python"], [])
        task.create_task(1, "Develop Profile", "Implement user profile","High", "21/12/2026", 8, ["Python"], [])
        result = task.create_task(1, "Test System", "Test both features","Medium", "25/12/2026", 5, ["Testing"], [1, 2])
        self.assertEqual(len(result["dependencies"]), 2)

    #the project ID boundaries
    def testProjectIDZero(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(0, "Develop Login", "Implement authentication","High", "20/12/2026", 8, ["Python"], [])

    def testProjectIDOne(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "Implement authentication","High", "20/12/2026", 8, ["Python"], [])
        self.assertEqual(result["project_id"], 1)

    def testProjectIDTwo(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(2, "Develop Login", "Implement authentication","High", "20/12/2026", 8, ["Python"], [])


if __name__ == "__main__":
    unittest.main()
