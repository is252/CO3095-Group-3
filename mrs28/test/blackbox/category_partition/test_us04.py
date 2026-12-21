import unittest
from source.project import Project

class TestUS04(unittest.TestCase):
    #catpart-us04-01: no changes
    def testNoChanges(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.update_project(1)
        self.assertEqual(project.projects[0]["name"], "Software Project")
        self.assertEqual(project.projects[0]["budget"], 5000)
        self.assertEqual(project.projects[0]["start_date"], "07/12/2026")
        self.assertEqual(project.projects[0]["end_date"], "29/12/2026")
        self.assertEqual(project.projects[0]["priority"], "High")

    #catpart-us04-02: an invalid project ID type
    def testInvalidProjectIDType(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project("1", name = "Updated Project")
        self.assertEqual(project.projects[0]["name"], "Software Project")

    #catpart-us04-03: a project ID that doesn't exist
    def testNonexistentProjectID(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project(2, name = "Updated Project")
        self.assertEqual(project.projects[0]["name"], "Software Project")

    #catpart-us04-04: an archived project
    def testUpdatedProject(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.projects[0]["status"] = "Archived"
        with self.assertRaises(ValueError):
            project.update_project(1, name = "Updated Project")
        self.assertEqual(project.projects[0]["name"], "Software Project")
        self.assertEqual(project.projects[0]["status"], "Archived")

    #catpart-us04-05: an empty project name
    def testEmptyProjectName(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, name = "")
        self.assertEqual(project.projects[0]["name"], "Software Project")

    #catpart-us04-06: a project with a duplicate name
    def testDuplciateProjectName(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.create_project("Website Project", 3000, "07/12/2026", "29/12/2026", "Medium")
        with self.assertRaises(ValueError):
            project.update_project(1, name = "Website Project")
        self.assertEqual(project.projects[0]["name"], "Software Project")
        self.assertEqual(project.projects[1]["name"], "Website Project")

    #catpart-us04-07: a negative budget
    def testNegativeBudget(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, budget = -100)
        self.assertEqual(project.projects[0]["budget"], 5000)

    #catpart-us04-08: an invalid budget type
    def testInvalidBudgetType(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, budget = "5000")
        self.assertEqual(project.projects[0]["budget"], 5000)

    #catpart-us04-09: an invalid start date
    def testInvalidStartDate(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, start_date = "07-12-2026")
        self.assertEqual(project.projects[0]["start_date"], "07/12/2026")

    #catpart-us04-10: end date is before the start date
    def testEndDateBeforeStartDate(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, end_date = "06/12/2026")
        self.assertEqual(project.projects[0]["end_date"], "29/12/2026")

    #catpart-us04-11: an invalid priority
    def testInvalidPriority(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, priority = "Urgent")
        self.assertEqual(project.projects[0]["priority"], "High")

    #catpart-us04-12: a task thats deadline is out of the updated dates
    def testDeadlineOutsideUpdatedDates(self):
        tasks = [{"task_id": 1, "project_id": 1, "deadline": "20/12/2026", "status": "To Do"}]
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, end_date = "19/12/2026")
        self.assertEqual(project.projects[0]["end_date"], "29/12/2026")
        self.assertEqual(tasks[0]["deadline"], "20/12/2026")

    #catpart-us04-13: active projects that have completed tasks
    def testArchiveProjectWithCompletedTasks(self):
        tasks = [{"task_id": 1, "project_id": 1, "deadline": "20/12/2026", "status": "Completed"}]
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.archive_project(1)
        self.assertEqual(project.projects[0]["status"], "Archived")
        self.assertEqual(tasks[0]["status"], "Completed")

    #catpart-us04-14: active projects that have unfinished tasks
    def testArchiveProjectWithUnfinishedTasks(self):
        tasks = [{"task_id": 1, "project_id": 1, "deadline": "20/12/2026", "status": "To Do"}]
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.archive_project(1)
        self.assertEqual(project.projects[0]["status"], "Active")
        self.assertEqual(tasks[0]["status"], "To Do")

    #catpart-us04-15: an already archived project
    def testArchiveAlreadyArchivedProject(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.projects[0]["status"] = "Archived"
        with self.assertRaises(ValueError):
            project.archive_project(1)
        self.assertEqual(project.projects[0]["status"], "Archived")

    #catpart-us04-16: archived projects that have no tasks
    def testDeleteArchivedProject(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.projects[0]["status"] = "Archived"
        result = project.delete_project(1)
        self.assertEqual(result["project_id"], 1)
        self.assertEqual(result["status"], "Archived")
        self.assertEqual(len(project.projects), 0)

    #catpart-us04-17: deleting active projects
    def testDeleteActiveProject(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.delete_project(1)
        self.assertEqual(len(project.projects), 1)
        self.assertEqual(project.projects[0]["status"], "Active")

    #catpart-us04-18: archived projects that have associsted tasks
    def testDeleteProjectWithAssociatedTasks(self):
        tasks = [{"task_id": 1, "project_id": 1, "deadline": "20/12/2026", "status": "Completed"}]
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.projects[0]["status"] = "Archived"
        with self.assertRaises(ValueError):
            project.delete_project(1)
        self.assertEqual(len(project.projects), 1)
        self.assertEqual(project.projects[0]["status"], "Archived")
        self.assertEqual(len(tasks), 1)

    #catpart-us04-19: a valid project update
    def testValidProjectUpdate(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.update_project(1, name = "Updated Project", budget = 7000, start_date = "08/12/2026", end_date = "31/12/2026", priority = "Medium")
        self.assertEqual(project.projects[0]["project_id"], 1)
        self.assertEqual(project.projects[0]["name"], "Updated Project")
        self.assertEqual(project.projects[0]["budget"], 7000)
        self.assertEqual(project.projects[0]["start_date"], "08/12/2026")
        self.assertEqual(project.projects[0]["end_date"], "31/12/2026")
        self.assertEqual(project.projects[0]["priority"], "Medium")
        self.assertEqual(project.projects[0]["status"], "Active")

if __name__ == "__main__":
    unittest.main()