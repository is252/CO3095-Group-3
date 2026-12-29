import unittest
from source.project import Project

class TestUS04(unittest.TestCase):
    #CT-us04-01: C1, C2 and C3 true
    def testInvalidUpdateProjectIDs(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.update_project(True)
        with self.assertRaises(ValueError):
            project.update_project("1")
        with self.assertRaises(ValueError):
            project.update_project(-1)

    #CT-us04-02: C4 false, C5 true
    def testUpdateNonexistentProject(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project(2)

    #CT-us04-03: C6 true
    def testUpdateArchivedProject(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.projects[0]["status"] = "Archived"
        with self.assertRaises(ValueError):
            project.update_project(1)
        self.assertEqual(project.projects[0]["status"], "Archived")

    #CT-us04-04: C7, C8, C9, C10 and C11 are true
    def testRetainExistingValues(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.update_project(1)
        self.assertEqual(project.projects[0]["name"], "Software Project")
        self.assertEqual(project.projects[0]["budget"], 5000)
        self.assertEqual(project.projects[0]["start_date"], "07/12/2026")
        self.assertEqual(project.projects[0]["end_date"], "29/12/2026")
        self.assertEqual(project.projects[0]["priority"], "High")

    #CT-us04-05: C12 is true
    def testInvalidNameType(self):
        project = Project()
        project.create_project("Sofwtare Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, name = 123)
        self.assertEqual(project.projects[0]["name"], "Sofwtare Project")

    #CT-us04-06: C13 is true, C13 is false and C14 is true
    def testInvalidNameLength(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, name = "AB")
        with self.assertRaises(ValueError):
            project.update_project(1, name = "A" * 101)
        self.assertEqual(project.projects[0]["name"], "Software Project")

    #CT-us04-07: C15 is true
    def testInvalidNameStart(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, name = "@Software")
        self.assertEqual(project.projects[0]["name"], "Software Project")

    #CT-us04-08: C16 is true and C17 is true
    def testDuplicateProjectName(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.create_project("Website Project", 3000, "07/12/2026", "29/12/2026", "Medium")
        with self.assertRaises(ValueError):
            project.update_project(1, name = "Website Project")
        self.assertEqual(project.projects[0]["name"], "Software Project")
        self.assertEqual(project.projects[1]["name"], "Website Project")

    #CT-us04-09: C18 true and C19 true
    def testInvalidBudgetType(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, budget = True)
        with self.assertRaises(ValueError):
            project.update_project(1, budget = "5000")
        self.assertEqual(project.projects[0]["budget"], 5000)

    #CT-us04-10: C20 is true and false, C21 is true
    def testInvalidBudgetRange(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, budget = -100)
        with self.assertRaises(ValueError):
            project.update_project(1, budget = 10000001)
        self.assertEqual(project.projects[0]["budget"], 5000)

    #CT-us04-11: C22 is true
    def testNonFiniteBudget(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, budget = float("nan"))
        self.assertEqual(project.projects[0]["budget"], 5000)

    #CT-us04-12: C23 true and C24 true
    def testNonCanonicalDates(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, start_date = "7/12/2026")
        with self.assertRaises(ValueError):
            project.update_project(1, end_date = "29/1/2027")
        self.assertEqual(project.projects[0]["start_date"], "07/12/2026")
        self.assertEqual(project.projects[0]["end_date"], "29/12/2026")

    #CT-us04-13: C25 is true and C26 is true
    def testInvalidDatesAndPriority(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, end_date = "06/12/2026")
        with self.assertRaises(ValueError):
            project.update_project(1, priority = "Urgent")
        self.assertEqual(project.projects[0]["end_date"], "29/12/2026")
        self.assertEqual(project.projects[0]["priority"], "High")

    #CT-us04-14: C27, C28 and C29 are true
    def testTaskDeadlinesOutlinesProjectsDates(self):
        tasks = [{"task_id": 1, "project_id": 1, "deadline": "20/12/2026", "status": "To Do"}]
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, start_date = "21/12/2026")
        with self.assertRaises(ValueError):
            project.update_project(1, end_date = "19/12/2026")
        self.assertEqual(project.projects[0]["start_date"], "07/12/2026")
        self.assertEqual(project.projects[0]["end_date"], "29/12/2026")

    #CT-us04-15: valid update and remaining conditions
    def testValidProjectUpdates(self):
        tasks = [{"task_id": 1, "project_id": 1, "deadline": "07/12/2026", "status": "To Do"}, {"task_id": 2, "project_id": 2, "deadline": "20/12/2026", "status": "To Do"}]
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.create_project("Website Project", 3000, "07/12/2026", "29/12/2026", "Medium")
        project.update_project(2, name = "Updated Website", budget = 4000, start_date = "08/12/2026", end_date = "31/12/2026", priority = "High")
        self.assertEqual(project.projects[1]["name"], "Updated Website")
        self.assertEqual(project.projects[1]["budget"], 4000)
        self.assertEqual(project.projects[1]["start_date"], "08/12/2026")
        self.assertEqual(project.projects[1]["end_date"], "31/12/2026")
        self.assertEqual(project.projects[1]["priority"], "High")
        self.assertEqual(project.projects[0]["name"], "Software Project")

    #CT-us04-16: C30, C31, C32 and C34 are true and C33 is false
    def testInvalidArchiveProjectIDs(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.archive_project(True)
        with self.assertRaises(ValueError):
            project.archive_project("1")
        with self.assertRaises(ValueError):
            project.archive_project(-1)
        with self.assertRaises(ValueError):
            project.archive_project(2)
        self.assertEqual(project.projects[0]["status"], "Active")

    #CT-us04-17: C35, C36 and C37 are both true and false
    def testProjectArchiving(self):
        tasks = [{"task_id": 1, "project_id": 1, "deadline": "20/12/2026", "status": "To Do"}, {"task_id": 2, "project_id": 2, "deadline": "20/12/2026", "status": "To Do"}]
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.create_project("Website Project", 3000, "07/12/2026", "29/12/2026", "Medium")
        with self.assertRaises(ValueError):
            project.archive_project(1)
        self.assertEqual(project.projects[0]["status"], "Active")
        tasks[0]["status"] = "Completed"
        project.archive_project(1)
        self.assertEqual(project.projects[0]["status"], "Archived")
        self.assertEqual(project.projects[1]["status"], "Active")
        with self.assertRaises(ValueError):
            project.archive_project(1)
        self.assertEqual(project.projects[0]["status"], "Archived")

    #CT-us04-18: an invalid deletion condition outcome
    def testInvalidProjectDeletion(self):
        tasks = [{"task_id": 1, "project_id": 1, "deadline": "20/12/2026", "status": "Completed"}]
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.archive_project(True)
        with self.assertRaises(ValueError):
            project.archive_project("1")
        with self.assertRaises(ValueError):
            project.archive_project(-1)
        with self.assertRaises(ValueError):
            project.archive_project(2)
        with self.assertRaises(ValueError):
            project.delete_project(1)
        self.assertEqual(len(project.projects), 1)
        project.projects[0]["status"] = "Archived"
        with self.assertRaises(ValueError):
            project.archive_project(1)
        self.assertEqual(len(project.projects), 1)
        self.assertEqual(project.projects[0]["status"], "Archived")

    #CT-us04-19: valid deletion and remaining condition outcomes
    def testValidProjectDeletion(self):
        tasks = [{"task_id": 1, "project_id": 1, "deadline": "20/12/2026", "status": "To Do"}]
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.create_project("Website Project", 3000, "07/12/2026", "29/12/2026", "Medium")
        project.projects[1]["status"] = ("Archived")
        result = project.delete_project(2)
        self.assertEqual(result["project_id"], 2)
        self.assertEqual(result["status"], "Archived")
        self.assertEqual(len(project.projects), 1)
        self.assertEqual(project.projects[0]["project_id"], 1)

if __name__ == "__main__":
    unittest.main()