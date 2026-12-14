import unittest
from source.task import Task

class TestUS07BVA(unittest.TestCase):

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

    #the task name boundaries
    def testNameBelowMinimum(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(  1, "AB", "Implement authentication","High", "2026-12-20", 8, ["Python"], [])

    def testNameMinimum(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "ABC", "Implement authentication","High", "2026-12-20", 8, ["Python"], [])
        self.assertEqual(len(result["name"]), 3)

    def testNameAboveMinimum(self):
        task = Task(projects = self.projects)
        result = task.create_task(            1, "ABCD", "Implement authentication","High", "2026-12-20", 8, ["Python"], [])
        self.assertEqual(len(result["name"]), 4)

    def testNameBelowMaximum(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "A" * 99, "Implement authentication","High", "2026-12-20", 8, ["Python"], [])
        self.assertEqual(len(result["name"]), 99)

    def testNameMaximum(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "A" * 100, "Implement authentication","High", "2026-12-20", 8, ["Python"], [])
        self.assertEqual(len(result["name"]), 100)

    def testNameAboveMaximum(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "A" * 101, "Implement authentication","High", "2026-12-20", 8, ["Python"], [])

    def testNameLowValue(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "", "Implement authentication","High", "2026-12-20", 8, ["Python"], [])

    def testNameMiddleValue(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "A" * 43, "Implement authentication","High", "2026-12-20", 8, ["Python"], [])
        self.assertEqual(len(result["name"]), 43)

    def testNameHighValue(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "A" * 150, "Implement authentication","High", "2026-12-20", 8, ["Python"], [])

    #the description boundaries
    def testDescriptionBelowMinimum(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "","High", "2026-12-20", 8, ["Python"], [])

    def testDescriptionMinimum(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "A","High", "2026-12-20", 8, ["Python"], [])
        self.assertEqual(len(result["description"]), 1)

    def testDescriptionAboveMinimum(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "AB","High", "2026-12-20", 8, ["Python"], [])
        self.assertEqual(len(result["description"]), 2)

    def testDescriptionBelowMaximum(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "A" * 499,"High", "2026-12-20", 8, ["Python"], [])
        self.assertEqual(len(result["description"]), 499)

    def testDescriptionMaximum(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "A" * 500,"High", "2026-12-20", 8, ["Python"], [])
        self.assertEqual(len(result["description"]), 500)

    def testDescriptionAboveMaximum(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "A" * 501,"High", "2026-12-20", 8, ["Python"], [])

    def testDescriptionMiddleValue(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "A" * 240,"High", "2026-12-20", 8, ["Python"], [])
        self.assertEqual(len(result["description"]), 240)

    def testDescriptionHighValue(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "A" * 750,"High", "2026-12-20", 8, ["Python"], [])

    #the boundaries for the estimated hours
    def testHoursBelowMinimum(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication","High", "2026-12-20", -0.01, ["Python"], [])

    def testHoursZero(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication","High", "2026-12-20", 0, ["Python"], [])

    def testHoursAboveZero(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "Implement authentication","High", "2026-12-20", 0.01, ["Python"], [])
        self.assertEqual(result["estimated_hours"], 0.01)

    def testHoursBelowMaximum(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "Implement authentication","High", "2026-12-20", 999.99, ["Python"], [])
        self.assertEqual(result["estimated_hours"], 999.99)

    def testHoursMaximum(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "Implement authentication","High", "2026-12-20", 1000, ["Python"], [])
        self.assertEqual(result["estimated_hours"], 1000)

    def testHoursAboveMaximum(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication","High", "2026-12-20", 1000.01, ["Python"], [])

    def testHoursLowValue(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication","High", "2026-12-20", -50, ["Python"], [])

    def testHoursMiddleValue(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "Implement authentication","High", "2026-12-20", 420, ["Python"], [])
        self.assertEqual(result["estimated_hours"], 420)

    def testHoursHighValue(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication","High", "2026-12-20", 1500, ["Python"], [])

    #the dealine boundaries

    def testDeadlineBeforeStart(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication","High", "2026-12-06", 8, ["Python"], [])

    def testDeadlineAtStart(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "Implement authentication","High", "2026-12-07", 8, ["Python"], [])
        self.assertEqual(result["deadline"], "2026-12-07")

    def testDeadlineAfterStart(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "Implement authentication","High", "2026-12-08", 8, ["Python"], [])
        self.assertEqual(result["deadline"], "2026-12-08")

    def testDeadlineBeforeEnd(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "Implement authentication","High", "2026-12-28", 8, ["Python"], [])
        self.assertEqual(result["deadline"], "2026-12-28")

    def testDeadlineAtEnd(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "Implement authentication","High", "2026-12-29", 8, ["Python"], [])
        self.assertEqual(result["deadline"], "2026-12-29")

    def testDeadlineAfterEnd(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication","High", "2026-12-30", 8, ["Python"], [])

    def testDeadlineLowValue(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication","High", "2026-11-20", 8, ["Python"], [])

    def testDeadlineMiddleValue(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "Implement authentication","High", "2026-12-17", 8, ["Python"], [])
        self.assertEqual(result["deadline"], "2026-12-17")

    def testDeadlineHighValue(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(1, "Develop Login", "Implement authentication","High", "2027-01-15", 8, ["Python"], [])

    #the dependency list boundaries
    def testZeroDependencies(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "Implement authentication","High", "2026-12-20", 8, ["Python"], [])
        self.assertEqual(len(result["dependencies"]), 0)

    def testOneDependency(self):
        task = Task(projects = self.projects)
        task.create_task(1, "Develop Login", "Implement authentication","High", "2026-12-20", 8, ["Python"], [])
        result = task.create_task(1, "Test Login", "Test authentication","Medium", "2026-12-25", 5, ["Testing"], [1])
        self.assertEqual(len(result["dependencies"]), 1)

    def testTwoDependencies(self):
        task = Task(projects = self.projects)
        task.create_task(1, "Develop Login", "Implement authentication","High", "2026-12-20", 8, ["Python"], [])
        task.create_task(1, "Develop Profile", "Implement user profile","High", "2026-12-21", 8, ["Python"], [])
        result = task.create_task(1, "Test System", "Test both features","Medium", "2026-12-25", 5, ["Testing"], [1, 2])
        self.assertEqual(len(result["dependencies"]), 2)

    #the project ID boundaries
    def testProjectIDZero(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(0, "Develop Login", "Implement authentication","High", "2026-12-20", 8, ["Python"], [])

    def testProjectIDOne(self):
        task = Task(projects = self.projects)
        result = task.create_task(1, "Develop Login", "Implement authentication","High", "2026-12-20", 8, ["Python"], [])
        self.assertEqual(result["project_id"], 1)

    def testProjectIDTwo(self):
        task = Task(projects = self.projects)
        with self.assertRaises(ValueError):
            task.create_task(2, "Develop Login", "Implement authentication","High", "2026-12-20", 8, ["Python"], [])


if __name__ == "__main__":
    unittest.main()
