import unittest
from source.project import Project

class TestUS03CategoryPartition(unittest.TestCase):
    #TSL test case1: checking that an empty project name is rejected
    def testEmptyName(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("", 5000, "07/12/2026", "29/12/2026", "High")

    #TSL test case2: check a name thats under the minimum length
    def testShortName(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("AB", 5000, "07/12/2026", "20/12/2026", "High")

    #TSL test case 3: check a name thats more than the maximum length
    def testLongName(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("A" * 101, 5000, "07/12/2026", "29/12/2026", "High")

    #TSL test case 4: check a name starting with a special character
    def testInvalidStartingCharacter(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("@Project", 5000, "07/12/2026", "29/12/2026", "High")

    #TSL test case 5: check that a project name is in a text format
    def testInvalidNameType(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project(123, 5000, "07/12/2026", "29/12/2026", "High")

    #TSL test case 6: create a project and try usinf its name again
    def testDuplicateName(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")

    #TSL test case 7:
    def testZeroBudget(self):
        project = Project()
        result = project.create_project("Software Project", 0, "07/12/2026", "29/12/2026", "High")
        self.assertEqual(result["budget"], 0)

    #TSL test case8: checking that a negative budget is rejected
    def testNegativeBudget(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("Software Project", -500, "07/12/2026", "29/12/2026", "High")

    #TSL test case 9: check a budget is above the maximum allowed
    def testAboveMaximumBudget(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("Software Project", 10000001, "07/12/2026", "29/12/2026", "High")

    #TSL test case 10: check that a text budget is rejected
    def testInvalidBudgetType(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("Software Project", "5000", "07/12/2026", "29/12/2026", "High")

    #TSL test case 11: check that a boolean budget is rejected
    def testBooleanBudget(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("Software Project", True, "07/12/2026", "29/12/2026", "High")

    #TSL test case 12: check that a non finite budget is rejected
    def testNonFiniteBudget(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("Software Project", float("nan"), "07/12/2026", "29/12/2026", "High")

    #TSL test case 13: check an incorrectly formatted start date
    def testInvalidStartDate(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("Software Project", 0, "2026-12-07", "29/12/2026", "High")

    #TSL test case 14: check an end date before the start date
    def testEndBeforeStart(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("Software Project", 5000, "07/12/2026", "06/12/2026", "High")

    #TSL test case 15: check an incorrectly formatted date
    def testInvalidEndDate(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("Software Project", 5000, "07/12/2026", "2026-12-29", "High")

    #TSL test case 16: check that an unsupported priority is rejected
    def testInvalidPriority(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "Urgent")

    #TSL test case 17: create a low priority project with valid dates
    def testLowPriorityAfterStart(self):
        project = Project()
        result = project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "Low")
        self.assertEqual(result["priority"], "Low")
        self.assertEqual(result["budget"],5000)
        self.assertEqual(result["start_date"], "07/12/2026")
        self.assertEqual(result["end_date"], "29/12/2026")
        self.assertEqual(result["name"],"Software Project")
        self.assertEqual(result["status"], "Active")

    #TSL test case 18: create a medium priority project with valid dates
    def testMediumPriorityAfterStart(self):
        project = Project()
        result = project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "Medium")
        self.assertEqual(result["priority"], "Medium")
        self.assertEqual(result["budget"],5000)
        self.assertEqual(result["start_date"], "07/12/2026")
        self.assertEqual(result["end_date"], "29/12/2026")
        self.assertEqual(result["name"],"Software Project")
        self.assertEqual(result["status"], "Active")

    #TSL test case 19: creaeting a high priority project with valid dates
    def testHighPriorityAfterStart(self):
        project = Project()
        result = project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        self.assertEqual(result["priority"], "High")
        self.assertEqual(result["budget"],5000)
        self.assertEqual(result["start_date"], "07/12/2026")
        self.assertEqual(result["end_date"], "29/12/2026")
        self.assertEqual(result["name"],"Software Project")
        self.assertEqual(result["status"], "Active")

    #TSL test case 20:create a low priority project lasting one day
    def testLowPriorityEqualDates(self):
        project = Project()
        result = project.create_project("Software Project", 5000, "07/12/2026", "07/12/2026", "Low")
        self.assertEqual(result["priority"], "Low")
        self.assertEqual(result["budget"],5000)
        self.assertEqual(result["start_date"], "07/12/2026")
        self.assertEqual(result["end_date"], "07/12/2026")
        self.assertEqual(result["name"],"Software Project")
        self.assertEqual(result["status"], "Active")

    #TSL test case 21: creating a medium priority project with equal dates
    def testMediumPriorityEqualDates(self):
        project = Project()
        result = project.create_project("Software Project", 5000, "07/12/2026", "07/12/2026", "Medium")
        self.assertEqual(result["priority"], "Medium")
        self.assertEqual(result["budget"],5000)
        self.assertEqual(result["start_date"], "07/12/2026")
        self.assertEqual(result["end_date"], "07/12/2026")
        self.assertEqual(result["name"],"Software Project")
        self.assertEqual(result["status"], "Active")

    #TSL test case 22: creating a high priority project with equal dates
    def testHighPriorityEqualDates(self):
        project = Project()
        result = project.create_project("Software Project", 5000, "07/12/2026", "07/12/2026", "High")
        self.assertEqual(result["priority"], "High")
        self.assertEqual(result["budget"],5000)
        self.assertEqual(result["start_date"], "07/12/2026")
        self.assertEqual(result["end_date"], "07/12/2026")
        self.assertEqual(result["name"],"Software Project")
        self.assertEqual(result["status"], "Active")

if __name__ == "__main__":
    unittest.main()