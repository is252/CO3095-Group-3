import unittest
from source.project import Project

class TestUS04Symbolic(unittest.TestCase):
    def setUp(self):
        self.tasks = []
        self.milestones = []
        self.project = Project(self.tasks, self.milestones)
        self.project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")

    #symtest-us04-01: testing a project id thats a boolean value
    def testBooleanProjectID(self):
        with self.assertRaises(ValueError):
            self.project.update_project(True)

    #symtest-us04-02: testing a negative number as the project ID
    def testNonPositiveProjectID(self):
        with self.assertRaises(ValueError):
            self.project.update_project(-1)

    #symtest-us04-03: testing a project that doesn't exist
    def testNonExistentProject(self):
        with self.assertRaises(ValueError):
            self.project.update_project(99)

    #symtest-us04-04: an archived project
    def testUpdatedArchivedProject(self):
        self.project.archive_project(1)
        with self.assertRaises(ValueError):
            self.project.update_project(1, budget = 6000)

    #symtest-us04-05: keeping the existing details
    def testRetainProjectDetails(self):
        self.project.update_project(1)
        result = self.project.projects[0]
        self.assertEqual(result["project_id"], 1)
        self.assertEqual(result["name"], "Software Project")
        self.assertEqual(result["budget"], 5000)
        self.assertEqual(result["start_date"], "07/12/2026")
        self.assertEqual(result["end_date"], "29/12/2026")
        self.assertEqual(result["priority"], "High")
        self.assertEqual(result["status"], "Active")

    #symtest-us04-06: testing an invalid name type
    def testInvalidNameType(self):
        with self.assertRaises(ValueError):
            self.project.update_project(1, name = 123)

    #symtest-us04-07: testing the name being under the minimum length
    def testNameBelowMinimum(self):
        with self.assertRaises(ValueError):
            self.project.update_project(1, name = "AB")

    #sytmtest-us04-08: the first character being in the worng format
    def testInvalidNameStart(self):
        with self.assertRaises(ValueError):
            self.project.update_project(1, name = "@Project")

    #symtest-us04-09: testing a project with the same name
    def testDuplicateProjectName(self):
        self.project.create_project("Website Project", 3000, "07/12/2026", "29/12/2026", "Medium")
        with self.assertRaises(ValueError):
            self.project.update_project(1, name = "website project")

    #symtest-us04-10: an invalid budget type
    def testInvalidBudgetType(self):
        with self.assertRaises(ValueError):
            self.project.update_project(1, budget = "5000")

    #symtest-us04-11: testing the budget not being in range
    def testInvalidBudgetRange(self):
        with self.assertRaises(ValueError):
            self.project.update_project(1, budget = -1)

    #symtest-us04-12: a non finite budget
    def testNonFiniteBudget(self):
        with self.assertRaises(ValueError):
            self.project.update_project(1, budget = float("nan"))

    #symtest-us04-13: testing the date not bein =g in the right format
    def testInvalidDateFormat(self):
        with self.assertRaises(ValueError):
            self.project.update_project(1, start_date = "2026-12-07")

    #symtest-us04-14: the end date being beofre the start date
    def testEndBeforeStart(self):
        with self.assertRaises(ValueError):
            self.project.update_project(1, end_date = "06/12/2026")

    #symtest-us04-15: testing the priority being invalid
    def testInvalidPriority(self):
        with self.assertRaises(ValueError):
            self.project.update_project(1, budget = "Urgent")

    #symtest-us04-16: testing a successful project update
    def testSuccessfulProjectUpdate(self):
        self.tasks.append({"task_id": 1, "project_id": 1, "deadline": "15/12/2026"})
        self.milestones.append({"task_id": 1, "project_id": 1, "target_date": "20/12/2026"})
        self.project.update_project(1, name = "Updated Project", budget = 8000, start_date = "08/12/2026", end_date = "28/12/2026", priority = "Medium")
        result = self.project.projects[0]
        self.assertEqual(result["project_id"], 1)
        self.assertEqual(result["budget"], 8000)
        self.assertEqual(result["start_date"], "08/12/2026")
        self.assertEqual(result["end_date"], "28/12/2026")
        self.assertEqual(result["priority"], "Medium")
        self.assertEqual(result["status"], "Active")
        self.assertEqual(len(self.project.projects), 1)

    #symtest-us04-17: testing archiving with a boolean project ID
    def testArchiveBooleanProjectID(self):
        with self.assertRaises(ValueError):
            self.project.archive_project(True)

    #symtest-us04-18: testing archiving with a negative project ID
    def testArchivePositiveProjectID(self):
        with self.assertRaises(ValueError):
            self.project.archive_project(-1)

    #symtest-us04-19: testing archiving with a project that doesnt exist
    def testArchiveNonExistentProject(self):
        with self.assertRaises(ValueError):
            self.project.archive_project(99)

    #symtest-us04-20: testing archiving a project that is already archived
    def testArchiveAlreadyArchivedProject(self):
        self.project.archive_project(1)
        with self.assertRaises(ValueError):
            self.project.archive_project(1)

    #symtest-us04-21: testing archiving a project that has unfinished tasks
    def testArchiveProjectWithUnfinishedTasks(self):
        self.tasks.append({"task_id": 1, "project_id": 1, "status": "In Progress"})
        with self.assertRaises(ValueError):
            self.project.archive_project(1)
        self.assertEqual(self.project.projects[0]["status"], "Active")

    #symtest-us04-22: testing archiving a project that has no tasks
    def testArchiveProjectWithoutTasks(self):
        self.project.archive_project(1)
        self.assertEqual(self.project.projects[0]["status"], "Archived")
        self.assertEqual(len(self.project.projects), 1)

    #symtest-us04-23: testing completed and unrelated tasks
    def testArchiveProjectWithCompletedTasks(self):
        self.project.create_project("Website Project", 3000, "07/12/2026", "29/12/2026", "Medium")
        self.tasks.append({"task_id": 1, "project_id": 1, "status": "Completed"})
        self.tasks.append({"task_id": 2, "project_id": 2, "status": "In Progress"})
        self.project.archive_project(1)
        self.assertEqual(self.project.projects[0]["status"], "Archived")
        self.assertEqual(self.project.projects[1]["status"], "Active")
        self.assertEqual(len(self.project.projects), 2)

    #symtest-us04-24: testing deleting a boolean project ID
    def testDeleteBooleanProjectID(self):
        with self.assertRaises(ValueError):
            self.project.delete_project(True)

    #symtest-us04-25: testing deleting a non positive project ID
    def testDeleteNonPositiveProjectID(self):
        with self.assertRaises(ValueError):
            self.project.delete_project(-1)

    #symtest-us04-26: testing deleting a project that doesnt exist
    def testDeleteNonExistentProject(self):
        with self.assertRaises(ValueError):
            self.project.delete_project(99)

    #symtest-us04-27: testing deleting an active project
    def testDeleteActiveProject(self):
        with self.assertRaises(ValueError):
            self.project.delete_project(1)
        self.assertEqual(len(self.project.projects),1)

    #symtest-us04-28: testing deleting a project with associated tasks
    def testDeleteProjectWithTasks(self):
        self.tasks.append({"task_id": 1, "project_id": 1, "status": "Completed"})
        self.project.archive_project(1)
        with self.assertRaises(ValueError):
            self.project.delete_project(1)
        self.assertEqual(len(self.project.projects), 1)

    #symtest-us04-29: deleteing a project with asscoiated milestone
    def testDeleteProjectWithMilestones(self):
        self.milestones.append({"task_id": 1, "project_id": 1, "target_date": "20/12/2026"})
        self.project.archive_project(1)
        with self.assertRaises(ValueError):
            self.project.delete_project(1)
        self.assertEqual(len(self.project.projects), 1)

    #symtest-us04-30: testing successful deletion
    def testSuccessfulProjectDeletion(self):
        self.project.archive_project(1)
        result = self.project.delete_project(1)
        self.assertEqual(result["project_id"], 1)
        self.assertEqual(result["name"], "Software Project")
        self.assertEqual(result["status"], "Archived")
        self.assertEqual(len(self.project.projects), 0)

    #symtest-us04-31: testing deleting a project with unrelated tasks and milestones
    def testDeleteProjectWithUnrelatedRecords(self):
        self.project.create_project("Website Project", 3000, "07/12/2026", "29/12/2026", "Medium")
        self.tasks.append({"task_id": 1, "project_id": 2, "status": "In Progress"})
        self.milestones.append({"task_id": 1, "project_id": 2, "target_date": "20/12/2026"})
        self.project.archive_project(1)
        result = self.project.delete_project(1)
        self.assertEqual(result["project_id"], 1)
        self.assertEqual(len(self.project.projects), 1)
        self.assertEqual(self.project.projects[0]["project_id"], 2)
        self.assertEqual(len(self.tasks), 1)
        self.assertEqual(len(self.milestones), 1)

if __name__ == "__main__":
    unittest.main()