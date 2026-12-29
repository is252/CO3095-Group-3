import unittest
from source.project import Project

class TestUS04(unittest.TestCase):
    #L1, L2 and L3: loops used when updating a project
    #LT-us04-01: checking what happend when there aren't any projects
    def testUpdateEmptyProjectList(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.update_project(1)

    #LT-us04-02: update projects that don't have any tasks
    def testUpdateOneProject(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.update_project(1, name = "Updated Project")
        self.assertEqual(project.projects[0]["name"], "Updated Project")

    #LT-us04-03: find the second projects and check its task deadline
    def testUpdateTwoProjects(self):
        tasks = [{"task_id": 1, "project_id": 2, "deadline": "20/12/2026", "status": "To Do"}]
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.create_project("Website Project", 3000, "07/12/2026", "29/12/2026", "Medium")
        project.update_project(2, name = "Updated Website")
        self.assertEqual(project.projects[1]["name"], "Updated Website")
        self.assertEqual(project.projects[0]["name"], "Software Project")

    #LT-us04-04: finding the 5th project and check 2 task deadlines
    def testUpdateMultipleProjects(self):
        tasks = [{"task_id": 1, "project_id": 5, "deadline": "20/12/2026", "status": "To Do"}, {"task_id": 2, "project_id": 5, "deadline": "22/12/2026", "status": "To Do"}]
        project = Project(tasks = tasks)
        for i in range(1, 6):
            project.create_project("Project " + str(i), 5000, "07/12/2026", "29/12/2026", "High")
        project.update_project(5, name = "Updated Project")
        self.assertEqual(project.projects[4]["name"], "Updated Project")

    #LT-us04-05: checking all 5 task deadlines before updting
    def testUpdateMultipleTasks(self):
        tasks = []
        for i in range(1, 6):
            tasks.append({"task_id": i, "project_id": 1, "deadline": "20/12/2026", "status": "To Do"})
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.update_project(1, end_date = "25/12/2026")
        self.assertEqual(project.projects[0]["end_date"], "25/12/2026")

    #L4 and L5: finding a project and checkig its unfinished tasks
    #LT-us04-06: try to archive a project when the list is empty
    def testArchiveEmptyProjectList(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.archive_project(1)

    #LT-us04-07: archive the only project when it has no tasks
    def testArchiveOneProject(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.archive_project(1)
        self.assertEqual(project.projects[0]["status"], "Archived")

    #LT-us04-08: finding the 2nd project and checkits completed task
    def testArchiveTwoProjects(self):
        tasks = [{"task_id": 1, "project_id": 2, "status": "Completed"}]
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.create_project("Website Project", 3000, "07/12/2026", "29/12/2026", "Medium")
        project.archive_project(2)
        self.assertEqual(project.projects[1]["status"], "Archived")
        self.assertEqual(project.projects[0]["status"], "Active")

    #LT-us04-09: finding the 5th project and check 2 completedtasks
    def testArchiveMultipleProjects(self):
        tasks = [{"task_id": 1, "project_id": 5, "status": "Completed"}, {"task_id": 2, "project_id": 5, "status": "Completed"}]
        project = Project(tasks = tasks)
        for i in range(1, 6):
            project.create_project("Project " + str(i), 5000, "07/12/2026", "29/12/2026", "High")
        project.archive_project(5)
        self.assertEqual(project.projects[4]["status"], "Archived")

    #LT-us04-10: checking that an unfinished 5th task stops archiving
    def testArchiveMultipleTasks(self):
        tasks = []
        for i in range(1, 5):
            tasks.append({"task_id": i, "project_id": 1, "status": "Completed"})
        tasks.append({"task_id": 5, "project_id": 1, "status": "In Progress"})
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.archive_project(1)
        self.assertEqual(project.projects[0]["status"], "Active")

    #L6 and L7: finding a project and checking for associated tasks
    #LT-us04-11: try to delete a project when the list is empty
    def testDeleteEmptyProjectList(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.delete_project(1)

    #LT-us04-12: deleting the only archived project with no tasks
    def testDeleteOneProject(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.projects[0]["status"] = "Archived"
        result = project.delete_project(1)
        self.assertEqual(result["project_id"], 1)
        self.assertEqual(len(project.projects), 0)

    #LT-us04-13: deleting the 2nd project when the task belongs to another project
    def testDeleteTwoProjects(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "Completed"}]
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.create_project("Website Project", 3000, "07/12/2026", "29/12/2026", "Medium")
        project.projects[1]["status"] = "Archived"
        result = project.delete_project(2)
        self.assertEqual(result["project_id"], 2)
        self.assertEqual(len(project.projects), 1)
        self.assertEqual(project.projects[0]["project_id"], 1)

    #LT-us04-14: finding the 5th project and checking 2 unrelated tasks
    def testDeleteMultipleProjects(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "Completed"}, {"task_id": 2, "project_id": 2, "status": "Completed"}]
        project = Project(tasks = tasks)
        for i in range(1, 6):
            project.create_project("Project " + str(i), 5000, "07/12/2026", "29/12/2026", "High")
        project.projects[4]["status"] = "Archived"
        result = project.delete_project(5)
        self.assertEqual(result["project_id"], 5)
        self.assertEqual(len(project.projects), 4)

    #LT-us04-15: checking 5 unrelated tasks before deleting the project
    def testDeleteWithUnrelatedTasks(self):
        tasks = []
        for i in range(1, 6):
            tasks.append({"task_id": i, "project_id": 1, "status": "Completed"})
            project = Project(tasks = tasks)
            project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
            project.create_project("Website Project", 3000, "07/12/2026", "29/12/2026", "Medium")
            project.projects[1]["status"] = "Archived"
            result = project.delete_project(2)
            self.assertEqual(result["project_id"], 2)
            self.assertEqual(len(project.projects), 1)

        #LT-us04-16: checking that an associated task in the 5th pass stops it from being deleted
    def testDeleteWithAssociatedTask(self):
        tasks = []
        for i in range(1, 5):
            tasks.append({"task_id": i, "project_id": 1, "status": "Completed"})
        tasks.append({"task_id": 5, "project_id": 2, "status": "Completed"})
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.create_project("Website Project", 3000, "07/12/2026", "29/12/2026", "Medium")
        project.projects[1]["status"] = "Archived"
        with self.assertRaises(ValueError):
            project.delete_project(2)
        self.assertEqual(len(project.projects), 2)
        self.assertEqual(project.projects[1]["status"], "Archived")

if __name__ == "__main__":
    unittest.main()