import unittest
from source.project import Project

class TestUS03Symbolic(unittest.TestCase):
    def setUp(self):
        self.project = Project()

    #symtest-us03-01: the name isn't a string
    def testInvalidNameType(self):
        with self.assertRaises(ValueError):
            self.project.create_project(123, 5000, "07/12/2026", "29/12/2026", "High")

    #symtest-us03-02: the name length is below 3 characters
    def testNameBelowMinimum(self):
        with self.assertRaises(ValueError):
            self.project.create_project("AB", 5000, "07/12/2026", "29/12/2026", "High")

    #symtest-us03-03: the name length is more than 100 characters
    def testNameAboveMaximum(self):
        with self.assertRaises(ValueError):
            self.project.create_project("A" * 101, 5000, "07/12/2026", "29/12/2026", "High")

    #symtest-us03-04: the name doesn't start with a aletter of number
    def testInvalidNameStart(self):
        with self.assertRaises(ValueError):
            self.project.create_project("~Project", 5000, "07/12/2026", "29/12/2026", "High")

    #sytest-us03-05: there is a duplication of project names
    def testDuplicateProjectName(self):
        self.project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            self.project.create_project("software project", 5000, "07/12/2026", "29/12/2026", "High")
        self.assertEqual(len(self.project.projects), 1)

    #symtest-us03-06: testing a budget that has a boolean value
    def testBooleanBudget(self):
        with self.assertRaises(ValueError):
            self.project.create_project("Software Project", True, "07/12/2026", "29/12/2026", "High")

    #symtest-us03-07: testing a budget that isn't a numerical value
    def testInvalidBudgetType(self):
        with self.assertRaises(ValueError):
            self.project.create_project("Software Project", "5000", "07/12/2026", "29/12/2026", "High")

    #symtest-us03-08: testing a budget that uses a negative number
    def testNegativeBudget(self):
        with self.assertRaises(ValueError):
            self.project.create_project("Software Project", -1, "07/12/2026", "29/12/2026", "High")

    #symtest-us03-09: the budget is more than the maximum number
    def testBudgetAboveMaximum(self):
        with self.assertRaises(ValueError):
            self.project.create_project("Software Project", 1000001, "07/12/2026", "29/12/2026", "High")

    #symtest-us03-10: the budget is a non finite value
    def testNonFiniteBudget(self):
        with self.assertRaises(ValueError):
            self.project.create_project("Software Project", float("nan"), "07/12/2026", "29/12/2026", "High")

    #symtest-us03-11: the start date parsing fails
    def testInvalidStartDate(self):
        with self.assertRaises(ValueError):
            self.project.create_project("Software Project", 5000, "2026-12-07", "29/12/2026", "High")

    #symtest-us03-12: the end date parsing fails
    def testInvalidEndDate(self):
        with self.assertRaises(ValueError):
            self.project.create_project("Software Project", 5000, "07/12/2026", "2026-12-29", "High")

    #symtest-us03-13: a wrong start date format
    def testNonCanonicalStartDate(self):
        with self.assertRaises(ValueError):
            self.project.create_project("Software Project", 5000, "7/12/2026", "29/12/2026", "High")

    #symtest-us03-14: a worng end date format
    def testNonCanonicalEndDate(self):
        with self.assertRaises(ValueError):
            self.project.create_project("Software Project", 5000, "07/12/2026", "9/12/2026", "High")

    #symtest-us03-15: the end date is before the start date
    def testEndBeforeTheStart(self):
        with self.assertRaises(ValueError):
            self.project.create_project("Software Project", 5000, "07/12/2026", "06/12/2026", "High")

    #symtest-us03-16: an invalid priority
    def testInvalidPriority(self):
        with self.assertRaises(ValueError):
            self.project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "Urgent")

    #symtest-us03-17: using valid inputs with an empty project list
    def testSuccessfulProjectCreation(self):
        result = self.project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        self.assertEqual(result["project_id"], 1)
        self.assertEqual(result["name"], "Software Project")
        self.assertEqual(result["budget"], 5000)
        self.assertEqual(result["start_date"], "07/12/2026")
        self.assertEqual(result["end_date"], "29/12/2026")
        self.assertEqual(result["priority"], "High")
        self.assertEqual(result["status"], "Active")
        self.assertEqual(len(self.project.projects), 1)
        self.assertEqual(self.project.projects[0], result)

    #symtest-us03-18: using valid inputs with an existing project
    def testSuccessfulSecondProjectCreation(self):
        self.project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        result = self.project.create_project("Website Project", 3000, "07/12/2026", "29/12/2026", "Medium")
        self.assertEqual(result["project_id"], 2)
        self.assertEqual(result["name"], "Website Project")
        self.assertEqual(result["budget"], 3000)
        self.assertEqual(result["start_date"], "07/12/2026")
        self.assertEqual(result["end_date"], "29/12/2026")
        self.assertEqual(result["priority"], "Medium")
        self.assertEqual(result["status"], "Active")
        self.assertEqual(len(self.project.projects), 2)
        self.assertEqual(self.project.projects[1], result)

if __name__ == "__main__":
    unittest.main()