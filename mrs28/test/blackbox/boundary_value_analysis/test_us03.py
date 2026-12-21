import unittest
from unittest import result

from source.project import Project

class TestUS03BVA(unittest.TestCase):
    #the project name boundaries
    def testNameBelowMinium(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("AB", 5000, "07/12/2026", "29/12/2026", "High")

    def testNameMinimum(self):
        project = Project()
        result = project.create_project("ABC", 5000, "07/12/2026", "29/12/2026", "High")
        self.assertEqual(len(result["name"]), 3)

    def testNameAboveMinimum(self):
        project = Project()
        result = project.create_project("ABCD", 5000, "07/12/2026", "29/12/2026", "High")
        self.assertEqual(len(result["name"]), 4)

    def testNameBelowMaximum(self):
        project = Project()
        result = project.create_project("A" * 99, 5000, "07/12/2026", "29/12/2026", "High")
        self.assertEqual(len(result["name"]), 99)

    def testNameMaximimum(self):
        project = Project()
        result = project.create_project("A" * 100, 5000, "07/12/2026", "29/12/2026", "High")
        self.assertEqual(len(result["name"]), 100)

    def testNameAboveMaximum(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("A" * 101, 5000, "07/12/2026", "29/12/2026", "High")

    def testNameLowValue(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("", 5000, "07/12/2026", "29/12/2026", "High")

    def testNameMiddleValue(self):
        project = Project()
        result = project.create_project("A" * 47, 5000, "07/12/2026", "29/12/2026", "High")
        self.assertEqual(len(result["name"]), 47)

    def testNameHighValue(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("A" * 150, 5000, "07/12/2026", "29/12/2026", "High")

    #the budget boundaries
    def testBudgetBelowMinimum(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("Software Project", -0.01, "07/12/2026", "29/12/2026", "High")

    def testBidgetMinumum(self):
        project = Project()
        result = project.create_project("Software Project", 0, "07/12/2026", "29/12/2026", "High")
        self.assertEqual(result["budget"], 0)

    def testBudgetAboveMinimum(self):
        project = Project()
        result = project.create_project("Software Project", 0.01, "07/12/2026", "29/12/2026", "High")
        self.assertEqual(result["budget"], 0.01)

    def testBudgetBelowMaximum(self):
        project = Project()
        result = project.create_project("Software Project", 999999.99, "07/12/2026", "29/12/2026", "High")
        self.assertEqual(result["budget"], 999999.99)

    def testBudgetMaximum(self):
        project = Project()
        result = project.create_project("Software Project", 1000000, "07/12/2026", "29/12/2026", "High")
        self.assertEqual(result["budget"], 1000000)

    def testBudgetAboveMaximum(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("Software Project", 1000000.01, "07/12/2026", "29/12/2026", "High")

    def testBudgetLowValue(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("Software Project", -250, "07/12/2026", "29/12/2026", "High")

    def testBudgetMiddleValue(self):
        project = Project()
        result = project.create_project("Software Project", 450000, "07/12/2026", "29/12/2026", "High")
        self.assertEqual(result["budget"], 450000)

    def testBudgetHighValue(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("Software Project", 1500000, "07/12/2026", "29/12/2026", "High")

    #the date boundaries
    def testEndDateBeforeStart(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("Software Project", 5000, "07/12/2026", "06/12/2026", "High")

    def testEndDateEqualStart(self):
        project = Project()
        result = project.create_project("Software Project", 5000, "07/12/2026", "07/12/2026", "High")
        self.assertEqual(result["start_date"], result["end_date"])

    def testEndDateAfterStart(self):
        project = Project()
        result = project.create_project("Software Project", 5000, "07/12/2026", "08/12/2026", "High")
        self.assertEqual(result["end_date"], "08/12/2026")

if __name__ == "__main__":
    unittest.main()