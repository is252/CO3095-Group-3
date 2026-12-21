import unittest
from unittest import result

from source.project import Project

class TestUs03(unittest.TestCase):
    #CT03-01 validation conditions false
    def testValidProject(self):
        project = Project()
        result = project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        self.assertEqual(result["name"], "Software Project")
        self.assertEqual(result["project_id"], 1)
        self.assertEqual(result["status"], "Active")

    #CT03-02: condition 1 true
    def testNameNotString(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project(123, 5000, "07/12/2026", "29/12/2026", "High")

    #CT03: condition 2 true
    def testNameTooShort(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("AB", 5000, "07/12/2026", "29/12/2026", "High")

    #CT03-04: condition 2 false and condition 3 true
    def testNameTooLong(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("A" * 101, 5000, "07/12/2026", "29/12/2026", "High")

    #CTO3-05: condition 4 true
    def testInvalidNameStart(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("@Project", 5000, "07/12/2026", "29/12/2026", "High")

    #CT03-06 condition 5 true
    def testDuplicateProject(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")

    #CT03-07: condition 5 false
    def testDifferentprojectName(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        result = project.create_project("Testing Project", 5000, "07/12/2026", "29/12/2026", "High")
        self.assertEqual(result["project_id"], 2)

    #ct03-08: condition 6 true
    def testBooleanBudget(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("Software Project", True, "07/12/2026", "29/12/2026", "High")

    #ct03-09: condition 7 true
    def testNonNumericBudget(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("Software Project", "5000", "07/12/2026", "29/12/2026", "High")

    #CT03-10: condition 8 true
    def testNegativeBudget(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("Software Project", -100, "07/12/2026", "29/12/2026", "High")

    #CT03-11: condition 8 false and condition 9 true
    def testExcessiveBudget(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("Software Project", 2000000, "07/12/2026", "29/12/2026", "High")

    #CT03-12: condition 10 rtue
    def testNonFiniteBudget(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("Software Project", float("nan"), "07/12/2026", "29/12/2026", "High")

    #CT03-13: condition 11 true
    def testNonCanonicalStartDate(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("Software Project", 5000, "20261207", "29/12/2026", "High")

    #CT03-14: condition 12 true
    def testNonCanonicalEndDate(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("Software Project", 5000, "07/12/2026", "20261229", "High")

    #CT03-15: condition 13 true
    def testEndBeforeStart(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("Software Project", 5000, "07/12/2026", "06/12/2026", "High")

    #CT03-16: condition 14 true
    def testInvalidProperty(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "Urgent")


if __name__ == "__main__":
    unittest.main()