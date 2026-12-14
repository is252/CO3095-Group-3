import unittest
from source.project import Project

class TestUS03(unittest.TestCase):
    #EP03-01
    def testValidName(self):
        project = Project()

        result = project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        self.assertEqual(result["name"], "Software Project")

    #EP03-02
    def testEmptyName(self):
        project = Project()

        with self.assertRaises(ValueError):
            project.create_project("", 5000, "2026-12-07", "2026-12-29", "High")

    #EP03-03
    def testShortName(self):
        project = Project()

        with self.assertRaises(ValueError):
            project.create_project("AB", 5000, "2026-12-07", "2026-12-29", "High")

    #EP03-04
    def testInvalidName(self):
        project = Project()

        with self.assertRaises(ValueError):
            project.create_project(123, 5000, "2026-12-07", "2026-12-29", "High")

    #EP03-05
    def testLongName(self):
        project = Project()

        with self.assertRaises(ValueError):
            project.create_project("A" * 101, 5000, "2026-12-07", "2026-12-29", "High")

    #EP03-06
    def testInvalidNameCharacter(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("@Project", 5000, "2026-12-07", "2026-12-29", "High")

    #EP03-07
    def testValidBudget(self):
        project = Project()
        result = project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        self.assertEqual(result["budget"], 5000)

    #EP03-08
    def testNegativeBudget(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("Software Project", -500, "2026-12-07", "2026-12-29", "High")

    #EP03-09
    def testExcessiveBudget(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("Software Project", 2000000, "2026-12-07", "2026-12-29", "High")

    #EP03-10
    def testInvalidBudget(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("Software Project", "abc", "2026-12-07", "2026-12-29", "High")

    #EP03-11
    def testValidDates(self):
        project = Project()
        result = project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        self.assertEqual(result["start_date"], "2026-12-07")
        self.assertEqual(result["end_date"], "2026-12-29")

    #EP03-12
    def testInvalidDateFormat(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("Software Project", 5000, "07/12/2026", "2026-12-29", "High")

    #EP03-13
    def testInvalidDateOrder(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("Software Project", 5000, "2026-12-29", "2026-12-07", "High")

    #EP03-14
    def testValidPriority(self):
        project = Project()
        result = project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        self.assertEqual(result["priority"], "High")

    #EP03-15
    def testInvalidPriority(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "Urgent")

    #EP03-16
    def testDuplicateName(self):
        project = Project()
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        with self.assertRaises(ValueError):
            project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        self.assertEqual(len(project.projects), 1)

if __name__ == "__main__":
    unittest.main()