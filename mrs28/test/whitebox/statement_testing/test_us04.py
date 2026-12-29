import unittest
from source.project import Project

class TestUS04(unittest.TestCase):
    #the statement testing for updating a project
    #ST-us04-01: checking invalid project IDs and a project that doesn't exist
    def testUpdateInvalidProjectID(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.update_project("1")
        with self.assertRaises(ValueError):
            project.update_project(-1)
        with self.assertRaises(ValueError):
            project.update_project(1)

    #ST-us04-02: cheking that an archived project can't be updates
    def testUpdateArchivedProject(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.projects[0]["status"] = "Archived"
        with self.assertRaises(ValueError):
            project.update_project(1, name = "Updated Project")

    #ST-us04-03: checking different validation rules for the project name
    def testUpdateInvalidName(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, name = 123)
        with self.assertRaises(ValueError):
            project.update_project(1, name = "AB")
        with self.assertRaises(ValueError):
            project.update_project(1, name = "@Project")

    #ST-us04-04: trying to rename a project that already has a name
    def testUpdateDuplication(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.create_project("Website Project", 3000, "07/12/2026", "29/12/2026", "Medium")
        with self.assertRaises(ValueError):
            project.update_project(1, name = "Website Project")

    #ST-us04- 05: checking that boolean and text values can't be used as the budget
    def testUpdateInvalidBudgetType(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, budget = True)
        with self.assertRaises(ValueError):
            project.update_project(1, budget = "5000")

    #ST-us04-06: checking that negative and non-finite budgets are rejected
    def testUpdateInvalidBudgetValue(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, budget = -100)
        with self.assertRaises(ValueError):
            project.update_project(1, budget = float("nan"))

    #ST-us04-07: checking that both project dates are in the right format
    def testInvalidDateFormat(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, start_date = "2026-12-07")
        with self.assertRaises(ValueError):
            project.update_project(1, start_date = "7/12/2026")
        with self.assertRaises(ValueError):
            project.update_project(1, end_date = "9/12/2026")

    #ST-us04-08: checking that the reversed dates and invalid priorities are rejected
    def testUpdateInvalidDatesAndPriority(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, end_date = "06/12/2026")
        with self.assertRaises(ValueError):
            project.update_project(1, priority = "Urgent")

    #ST-us04-09: checking that the new project dates are using the current task dealdines
    def testUpdateTaskDeadlineOutsideDates(self):
        tasks = [{"task_id": 1, "project_id": 1, "deadline": "20/12/2026", "status": "To Do"}]
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, end_date = "19/12/2026")
        self.assertEqual(project.projects[0]["end_date"], "29/12/2026")

    #ST-us04-10: checking that the current details are kept when there arent any changes
    def testUpdateRetainExistingValues(self):
        project = Project()
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.update_project(1)
        self.assertEqual(project.projects[0]["name"], "Software Project")
        self.assertEqual(project.projects[0]["budget"], 5000)
        self.assertEqual(project.projects[0]["start_date"], "07/12/2026")
        self.assertEqual(project.projects[0]["end_date"], "29/12/2026")
        self.assertEqual(project.projects[0]["priority"], "High")

    #ST-us04-11: updating all the project details using valid values
    def testSuccessfulUpdate(self):
        tasks = [{"task_id": 1, "project_id": 1, "deadline": "20/12/2026", "status": "To Do"}]
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.update_project(1, name = "Updated Project", budget = 6000, start_date = "08/12/2026", end_date = "30/12/2026", priority = "Medium")
        self.assertEqual(project.projects[0]["name"], "Updated Project")
        self.assertEqual(project.projects[0]["budget"], 6000)
        self.assertEqual(project.projects[0]["start_date"], "08/12/2026")
        self.assertEqual(project.projects[0]["end_date"], "30/12/2026")
        self.assertEqual(project.projects[0]["priority"], "Medium")

    #the statement testing for archiving a project
    #ST-us04-12: checking the ID and project status befroe archiving
    def testArchivingInvalidProject(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.archive_project("1")
        with self.assertRaises(ValueError):
            project.archive_project(-1)
        with self.assertRaises(ValueError):
            project.archive_project(1)
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.projects[0]["status"] = "Archived"
        with self.assertRaises(ValueError):
            project.archive_project(1)

    #ST-us04-13: checking that a project can only be archoved once the tasks are finished
    def testArchiveTaskStatus(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "In Progress"}]
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.archive_project(1)
        self.assertEqual(project.projects[0]["status"], "Active")
        tasks[0]["status"] = "Completed"
        project.archive_project(1)
        self.assertEqual(project.projects[0]["status"], "Archived")

    #the statement testing for deleting a project
    def testDeleteInvalidProject(self):
        project = Project()
        with self.assertRaises(ValueError):
            project.delete_project("1")
        with self.assertRaises(ValueError):
            project.delete_project(-1)
        with self.assertRaises(ValueError):
            project.delete_project(1)
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.delete_project(1)
        self.assertEqual(len(project.projects), 1)

    #ST-us04-15: checking that an archoved project can only be deleted without an associated tasks
    def testDeleteAssociatedTasks(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "Completed"}]
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.projects[0]["status"] = "Archived"
        with self.assertRaises(ValueError):
            project.delete_project(1)
        self.assertEqual(len(project.projects), 1)
        tasks.clear()
        result = project.delete_project(1)
        self.assertEqual(result["project_id"], 1)
        self.assertEqual(len(project.projects), 0)

    #st-us04-16: checking that updated project dates include the milestone target dates
    def testUpdateMilestoneOutsideDates(self):
        milestones = [{"milestone_id": 1, "project_id": 1, "target_date": "20/12/2026", "status": "To Do"}]
        project = Project(milestones = milestones)
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, end_date = "19/12/2026")
        self.assertEqual(project.projects[0]["end_date"], "29/12/2026")

    #st-us04-17: checking that a project with associated milestones can't be deleted
    def testDeleteAssociatedMilestones(self):
        milestones = [{"milestone_id": 1, "project_id": 1, "target_date": "20/12/2026", "status": "To Do"}]
        project = Project(milestones = milestones)
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")
        project.projects[0]["status"] = "Archived"
        with self.assertRaises(ValueError):
            project.delete_project(1)
        self.assertEqual(len(project.projects), 1)

if __name__ == "__main__":
    unittest.main()