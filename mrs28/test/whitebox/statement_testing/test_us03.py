import unittest
from source.project import Project

class TestUS03(unittest.TestCase):
    #ST03-01: checking that a valid project is created and sorted
    def testValidProject(self):
        project = Project()
        result = project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        self.assertIn(result, project.projects)
        self.assertEqual(result["project_id"], 1)
        self.assertEqual(result["name"], "Software Project")
        self.assertEqual(result["status"], "Active")
        self.assertEqual(len(project.projects), 1)

    #ST03-02: executing the error for a name that is not in a text format
    def testInvalidNameType(self):
        with self.assertRaises(ValueError):
            Project().create_project(123, 5000, "07/12/2026", "29/12/2026", "High")

    #ST03-03: executing the name length validation error
    def testInvalidNameLength(self):
        with self.assertRaises(ValueError):
            Project().create_project("AB", 5000, "07/12/2026", "29/12/2026", "High")

    #ST03-04: checking that a name can't start with a symbol
    def testInvalidNameStart(self):
        with self.assertRaises(ValueError):
            Project().create_project("@Project", 5000, "07/12/2026", "29/12/2026", "High")

    #ST03-05: creating a project and attempting to make it again
    def testDuplicateProject(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")

    #ST03-06: checking that a boolean is rejected as a budget
    def testBooleanBudget(self):
        with self.assertRaises(ValueError):
            Project().create_project("Software Project", True, "07/12/2026", "29/12/2026", "High")

    #ST03-07: executing the error for a non-numeric budget
    def testInvalidBudgetType(self):
        with self.assertRaises(ValueError):
            Project().create_project("Software Project", "5000", "07/12/2026", "29/12/2026", "High")

    #ST03-08: executing the budget range vaidation error
    def testInvalidBudgetRange(self):
        with self.assertRaises(ValueError):
            Project().create_project("Software Project", -100, "07/12/2026", "29/12/2026", "High")

    #ST03-09: use NaN to execute the finite budget check
    def testNonFiniteBudget(self):
        with self.assertRaises(ValueError):
            Project().create_project("Software Project", float("nan"), "07/12/2026", "29/12/2026", "High")

    #ST03-10: check that the start date uses the YYYY-MM-DD format
    def testInvalidStartDate(self):
        with self.assertRaises(ValueError):
            Project().create_project("Software Project", 5000, "7/12/2026", "29/12/2026", "High")

    #ST03-11: check thtat the end date uses the YYYY-MM-DD format
    def testInvalidEndDate(self):
        with self.assertRaises(ValueError):
            Project().create_project("Software Project", 5000, "07/12/2026", "9/12/2026", "High")

    #ST03-12: checking that the end date is not before the start
    def testEndBeforeStart(self):
        with self.assertRaises(ValueError):
            Project().create_project("Software Project", 5000, "07/12/2026", "06/12/2026", "High")

    #ST03-13: executing the invalid priority error
    def testInvalidPriority(self):
        with self.assertRaises(ValueError):
            Project().create_project("Software Project", 5000, "06/12/2026", "29/12/2026", "Urgent")

if __name__ == "__main__":
    unittest.main()