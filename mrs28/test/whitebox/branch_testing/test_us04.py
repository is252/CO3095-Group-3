import unittest
from idlelib.debugger_r import restart_subprocess_debugger

from black.brackets import Priority

from source.project import  Project

class TestUS04(unittest.TestCase):
    #BT-us04-01: checking invalid project IDs and a missing project
    def testInvalidUpdateID(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.update_project("1")
        with self.assertRaises(ValueError):
            project.update_project(-1)
        with self.assertRaises(ValueError):
            project.update_project(1)

    #BT-us04-02: checking that archived projects can't be updates
    def testUpdateArchivedProject(self):
        project = Project()
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        project.projects[0]["status"] = "Archived"
        with self.assertRaises(ValueError):
            project.update_project(1)

    #BT-us04-03: keeping the current details when thare are no changes made
    def testRetainProjectDetails(self):
        project = Project()
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        project.update_project(1)
        self.assertEqual(project.projects[0]["name"], "Software Project")
        self.assertEqual(project.projects[0]["budget"], 5000)
        self.assertEqual(project.projects[0]["start_date"], "2026-12-07")
        self.assertEqual(project.projects[0]["end_date"], "2026-12-29")
        self.assertEqual(project.projects[0]["priority"], "High")

    #BT-us04-04: checking the different project name validation branches
    def testInvalidProjectName(self):
        project = Project()
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, name = 123)
        with self.assertRaises(ValueError):
            project.update_project(1, name = "AB")
        with self.assertRaises(ValueError):
            project.update_project(1, name = "A" * 101)
        with self.assertRaises(ValueError):
            project.update_project(1, name = "@Software")

    #BT-us04-05: checking that dupplicate project names aren't accepted
    def testDuplicateProjectName(self):
        project = Project()
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        project.create_project("Website Project", 3000, "2026-12-07", "2026-12-29", "Medium")
        with self.assertRaises(ValueError):
            project.update_project(1, name = "Website Project")

    #BT-us04-06: checking the different budget validation branches
    def testInvalidBudget(self):
        project = Project()
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, budget = True)
        with self.assertRaises(ValueError):
            project.update_project(1, budget = "5000")
        with self.assertRaises(ValueError):
            project.update_project(1, budget = -1)
        with self.assertRaises(ValueError):
            project.update_project(1, budget = 10000001)
        with self.assertRaises(ValueError):
            project.update_project(1, budget =float("nan"))

    #BT-us04-07: checking invalid date formats and reversed dates
    def testInvalidProjectData(self):
        project = Project()
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, start_date = "invalid")
        with self.assertRaises(ValueError):
            project.update_project(1, start_date = "20261207")
        with self.assertRaises(ValueError):
            project.update_project(1, end_date = "20261229")
        with self.assertRaises(ValueError):
            project.update_project(1, end_date = "2026-12-06")

    #BT-us04-08: checking that an invalid priority isn't accepted
    def testInvalidPriority(self):
        project = Project()
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, priority = "Urgent")

    #BT-us04-09: checking deadlines before and after the project deadlines
    def testInvalidTaskDeadline(self):
        tasks = [{"task_id": 1, "project_id": 1, "deadline": "2026-12-20", "status": "To Do"}]
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, start_date = "2026-12-21")
        with self.assertRaises(ValueError):
            project.update_project(1, end_date = "2026-12-19")

    #BT-us04-10: finding and updating the right project
    def testSuccessfulUpdate(self):
        tasks = [{"task_id": 1, "project_id": 1, "deadline": "2026-12-20", "status": "To Do"}, {"task_id": 2, "project_id": 2, "deadline": "2026-12-20", "status": "To Do"}]
        project = Project()
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        project.create_project("Website Project", 3000, "2026-12-07", "2026-12-29", "Medium")
        project.update_project(2, name = "Updated Website", budget = 4000, start_date = "2026-12-10", end_date = "2026-12-25", priority = "Low")
        self.assertEqual(project.projects[1]["name"], "Updated Website")
        self.assertEqual(project.projects[1]["budget"], 4000)
        self.assertEqual(project.projects[1]["start_date"], "2026-12-10")
        self.assertEqual(project.projects[1]["end_date"], "2026-12-25")
        self.assertEqual(project.projects[1]["priority"], "Low")
        self.assertEqual(project.projects[0]["name"], "Software Project")

    #BT-us04-11: checking invalid IDs, missing projects and archived projects
    def testInvalidArchive(self):
        project = Project()
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        with self.assertRaises(ValueError):
            project.archive_project("1")
        with self.assertRaises(ValueError):
            project.archive_project(-1)
        with self.assertRaises(ValueError):
            project.archive_project(2)
        project.projects[0]["status"] = "Archived"
        with self.assertRaises(ValueError):
            project.archive_project(1)

    #BT-us04-12: checking that unifinished tasks aren't archived
    def testArchiveUnfinishedTasks(self):
        tasks = [{"task_id": 1, "project_id": 1, "deadline": "2026-12-20", "status": "In Progress"}]
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        with self.assertRaises(ValueError):
            project.archive_project(1)
        self.assertEqual(project.projects[0]["status"], "Active")

    #BT-us03-13: archiving aproject that has finished tasks
    def testSuccessfulArchive(self):
        tasks = [{"task_id": 1, "project_id": 1, "deadline": "2026-12-20", "status": "To Do"}, {"task_id": 2, "project_id": 2, "deadline": "2026-12-20", "status": "Completed"}]
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        project.create_project("Website Project", 3000, "2026-12-07", "2026-12-29", "Medium")
        project.archive_project(2)
        self.assertEqual(project.projects[1]["status"], "Archived")
        self.assertEqual(project.projects[0]["status"], "Active")

    #BT-us04-14: checking the branches that stop deletion
    def testInvalidDeletion(self):
        tasks = [{"task_id": 1, "project_id": 1, "deadline": "2026-12-20", "status": "Completed"}]
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        with self.assertRaises(ValueError):
            project.delete_project("1")
        with self.assertRaises(ValueError):
            project.delete_project(-1)
        with self.assertRaises(ValueError):
            project.delete_project(2)
        with self.assertRaises(ValueError):
            project.delete_project(1)
        project.projects[0]["status"] = "Archived"
        with self.assertRaises(ValueError):
            project.delete_project(1)
        self.assertEqual(len(project.projects), 1)

    #BT-us04-15: deleting the right archived project
    def testSuccessfulDeletion(self):
        tasks = [{"task_id": 1, "project_id": 1, "deadline": "2026-12-20", "status": "To Do"}]
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        project.create_project("Website Project", 3000, "2026-12-07", "2026-12-29", "Medium")
        project.projects[1]["status"] = "Archived"
        result = project.delete_project(2)
        self.assertEqual(result["project_id"], 2)
        self.assertEqual(len(project.projects), 1)
        self.assertEqual(project.projects[0]["project_id"], 1)

if __name__ == "__main__":
    unittest.main()