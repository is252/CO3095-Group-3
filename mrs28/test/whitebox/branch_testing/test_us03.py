import unittest
from source.project import Project

class TestUS03(unittest.TestCase):
    #BT03-01: creating the first project when the list is empyt
    def testEmptyProjectList(self):
        project = Project()
        result = project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        self.assertEqual(result["project_id"], 1)

    #BT03-02: creating a different project when one already exists
    def testExistingProject(self):
        project = Project()
        project.create_project("First Project", 5000, "07/12/2026", "29/12/2026", "High")
        result = project.create_project("Second Project", 3000, "07/12/2026", "29/12/2026", "Medium")
        self.assertEqual(result["project_id"], 2)
        self.assertEqual(len(project.projects), 2)

    #BT03-03: excercise the branch where a duplicate is found
    def testDuplicateProject(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")

    #BT03-04: taking the branch that rejects non-text names
    def testInvalidNameType(self):
        with self.assertRaises(ValueError):
            Project().create_project(123, 5000, "07/12/2026", "29/12/2026", "High")

    #BT03-05: take the branch that rejects short names
    def testInvalidNameLength(self):
        with self.assertRaises(ValueError):
            Project().create_project("AB", 5000, "07/12/2026", "29/12/2026", "High")

    #BT03-06: checking the branch for an invalid starting chracter
    def testInvalidNameStart(self):
        with self.assertRaises(ValueError):
            Project().create_project("@Project", 5000, "07/12/2026", "29/12/2026", "High")

    #BT03-07: checking the branch that rejects boolean budgets
    def testBooleanBudget(self):
        with self.assertRaises(ValueError):
            Project().create_project("Software Project", True, "07/12/2026", "29/12/2026", "High")

    #BT03-08: checking the branch for a non numeric budget
    def testInvalidBudgetType(self):
        with self.assertRaises(ValueError):
            Project().create_project("Software Project", "5000", "07/12/2026", "29/12/2026", "High")

    #BT03-09: excercise the invalid budget range branch
    def testInvalidBudgetRange(self):
        with self.assertRaises(ValueError):
            Project().create_project("Software Project", -100, "07/12/2026", "29/12/2026", "High")

    #BT03-10: use NaN to reach the non finite budget branch
    def testNonFiniteBudget(self):
        with self.assertRaises(ValueError):
            Project().create_project("Software Project", float("nan"), "07/12/2026", "29/12/2026", "High")

    #BT03-11: excercise the invalid start date formay branch
    def testInvalidStartDate(self):
        with self.assertRaises(ValueError):
            Project().create_project("Software Project", 5000, "7/12/2026", "29/12/2026", "High")

    #BT03-12: excercising the invalid end date format branch
    def testInvalidEndDate(self):
        with self.assertRaises(ValueError):
            Project().create_project("Software Project", 5000, "07/12/2026", "9/12/2026", "High")

    #BT03-13: take the branch where the end is before the start
    def testEndBeforeStart(self):
        with self.assertRaises(ValueError):
            Project().create_project("Software Project", 5000, "07/12/2026", "06/12/2026", "High")

    #BT04-14: taking thr branch that rejects an invalid priority
    def testInvalidPriority(self):
        with self.assertRaises(ValueError):
            Project().create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "Urgent")

if __name__ == '__main__':
    unittest.main()