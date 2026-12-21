import unittest
from source.project import Project

class TestUS04(unittest.TestCase):
    #EP-us04-01: valid project update
    def testValidProjectUpdate(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.update_project(1, name = "Updated Project", budget = 8000, start_date = "08/12/2026", end_date = "30/12/2026", priority = "Medium")
        self.assertEqual(project.projects[0]["name"], "Updated Project")
        self.assertEqual(project.projects[0]["budget"], 8000)
        self.assertEqual(project.projects[0]["start_date"], "08/12/2026")
        self.assertEqual(project.projects[0]["end_date"], "30/12/2026")
        self.assertEqual(project.projects[0]["priority"], "Medium")

    #EP-us04-02: keeping the existing project details
    def testRetainingProjectDetails(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.update_project(1)
        self.assertEqual(project.projects[0]["name"], "Software Project")
        self.assertEqual(project.projects[0]["budget"], 5000)
        self.assertEqual(project.projects[0]["start_date"], "07/12/2026")
        self.assertEqual(project.projects[0]["end_date"], "29/12/2026")
        self.assertEqual(project.projects[0]["priority"], "High")

    #EP-us04-03: an invalid project ID
    def testUpdateInvalidProjectID(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project("abc")

    #EP-us04-04: updating a project that doesn't exist
    def testUpdateNonexistentProject(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project(99)

    #EP-us04-05: updating an archived project
    def testUpdateArchivedProject(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.projects[0]["status"] = "Archived"
        with self.assertRaises(ValueError):
            project.update_project(1, budget = 8000)

    #EP-us04-06: an invalid project name
    def testUpdateInvalidName(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, name = "")

    #EP-us04-07: a project with a duplicated name
    def testUpdateDuplicateName(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.create_project("Website Project", 3000, "07/12/2026", "29/12/2026", "Medium")
        with self.assertRaises(ValueError):
            project.update_project(1, name = "Website Project")

    #EP-us04-08: a negative project budget
    def testUpdateNegativeBudget(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, budget = -500)

    #EP-us04-09: a budget that is more than the maxiumum
    def testUpdateExcessiveBudget(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, budget = 2000000)

    #EP-us04-10: an invalid date format
    def testUpdateInvalidDate(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, start_date = "2026-12-07")

    #EP-us04-11: an invalid project priority
    def testUpdateInvalidPriority(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, priority = "Urgent")

    #EP-us04-12: a task with a deadline thats outside of the projects dates
    def testUpdateInvalidTaskDeadline(self):
        tasks = [{"task_id": 1, "project_id": 1, "deadline": "20/12/2026", "status": "To Do"}]
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, end_date = "18/12/2026")
        self.assertEqual(project.projects[0]["end_date"], "29/12/2026")

    #EP-us04-13: archiving a project that doesn't have tasks
    def testValidArchiveProject(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.archive_project(1)
        self.assertEqual(project.projects[0]["status"], "Archived")

    #EP-us04-14:archiving an already archived project
    def testArchiveArchivedProject(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.projects[0]["status"] = "Archived"
        with self.assertRaises(ValueError):
            project.archive_project(1)

    #EP-us04-15: archiving a project that has tasks completed
    def testArchiveCompletedTasks(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "Completed"}]
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.archive_project(1)
        self.assertEqual(project.projects[0]["status"], "Archived")

    #EP-us04-16: archiving a project that has tasks that aren't finished
    def testArchiveUnfinishedTasks(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "In Progress"}]
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.archive_project(1)
        self.assertEqual(project.projects[0]["status"], "Active")

    #EP-us04-17: deleting an archived project
    def testValidDeleteProject(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.projects[0]["status"] = "Archived"
        result = project.delete_project(1)
        self.assertEqual(result["project_id"], 1)
        self.assertEqual(project.projects, [])

    #EP-us04-18: deleting an active project
    def testDeleteActiveProject(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.delete_project(1)
        self.assertEqual(len(project.projects), 1)

    #EP-us04-19: deleting a project that has associated tasks
    def testDeleteAssociatedTasks(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "Completed"}]
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.projects[0]["status"] = "Archived"
        with self.assertRaises(ValueError):
            project.delete_project(1)
        self.assertEqual(len(project.projects), 1)

    #EP-us04-20: deleting a project that doesn't exist
    def testDeleteNonexistentProject(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.projects[0]["status"] = "Archived"
        with self.assertRaises(ValueError):
            project.delete_project(99)

if __name__ == "__main__":
    unittest.main()
