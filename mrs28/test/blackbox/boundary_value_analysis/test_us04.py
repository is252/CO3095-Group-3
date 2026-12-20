import unittest

from networkx.algorithms.bipartite.projection import projected_graph

from source.project import Project

class testUS04(unittest.TestCase):
    #BVA-us04-01: project ID is at 0
    def testZeroProjectID(self):
        project = Project()
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        with self.assertRaises(ValueError):
            project.update_project(0, budget = 8000)

    #BVA-us04-02: the project ID is at the minimum
    def testMinimumProjectID(self):
        project = Project()
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        project.update_project(1, budget = 8000)
        self.assertEqual(project.projects[0]["budget"], 8000)

    #BVA-us04-03: the project ID is more than the minimum
    def testAboveMinimumProjectID(self):
        project = Project()
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        project.create_project("Website Project", 3000, "2026-12-07", "2026-12-29", "Medium")
        project.update_project(2, budget = 8000)
        self.assertEqual(project.projects[1]["budget"], 8000)

    #BVA-us04-04: project name below the minimum length
    def testNameBelowMinimum(self):
        project = Project()
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, name = "AB")

    #BVA-us04-05: project name at the minimum length
    def testNameAtMinimum(self):
        project = Project()
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        project.update_project(1, name = "ABC")
        self.assertEqual(project.projects[0]["name"], "ABC")

    #BVA-us04-06: the project name is more than the minimum length
    def testNameAboveMinimum(self):
        project = Project()
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        project.update_project(1, name = "ABCD")
        self.assertEqual(project.projects[0]["name"], "ABCD")

    #BVA-us04-07: the project name is under the maximum length
    def testNameBelowMaximum(self):
        project = Project()
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        project.update_project(1, name = "ABCD")
        self.assertEqual(project.projects[0]["name"], "ABCD")

    #BVA-us04-08: project name at the maximum length
    def testNameAtMaximum(self):
        project = Project()
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        project.update_project(1, name = "A" * 100)
        self.assertEqual(len(project.projects[0]["name"]), 100)

    #BVA-us04-09: the project name is more than the maximum length
    def testNameAboveMaximum(self):
        project = Project()
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, name = "A" * 101)

    #BVA-us04-10: the budget is under the minimum
    def testBudgetBelowMinimum(self):
        project = Project()
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, budget = -0.01)

    #BVA-us04-11: budget at the minium
    def testBudgetAtMinimum(self):
        project = Project()
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        project.update_project(1, budget = 0)
        self.assertEqual(project.projects[0]["budget"], 0)

    #BVA-us04-12: the budget is above the minimum
    def testBudgetAboveMinimum(self):
        project = Project()
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        project.update_project(1, budget = 0.01)
        self.assertEqual(project.projects[0]["budget"], 0.01)

    #BVA-US04-13: the budget is under the maximum
    def testBudgetBelowMaximum(self):
        project = Project()
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        project.update_project(1, budget = 999999.99)
        self.assertEqual(project.projects[0]["budget"], 999999.99)

    #BVA-us04-14: the budget is at the maximum
    def testBudgetAtMaximum(self):
        project = Project()
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        project.update_project(1, budget = 1000000)
        self.assertEqual(project.projects[0]["budget"], 1000000)

    #BVA-us04-15: the budget is more than the maximum
    def testBudgetAboveMaximum(self):
        project = Project()
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, budget = 1000000.01)

    #BVA-us04-16: the end date is right before the start date
    def testEndDateBeforeStart(self):
        project = Project()
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, end_date = "2026-12-06")

    #BVA-us04-17: end date equal to the start
    def testEndDateEqualStart(self):
        project = Project()
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        project.update_project(1, end_date = "2026-12-07")
        self.assertEqual(project.projects[0]["end_date"], "2026-12-07")

    #BVA-us04-18:end date after the start date
    def testEndDatEAfterStart(self):
        project = Project()
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        project.update_project(1, end_date = "2026-12-08")
        self.assertEqual(project.projects[0]["end_date"], "2026-12-08")

    #BVA-us04-19: task deadline bfore the updated end date
    def testDeadlineBeforeEnd(self):
        tasks = [{"task_id": 1, "project_id": 1, "deadline": "2026-12-20", "status": "To Do"}]
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        project.update_project(1, end_date = "2026-12-21")
        self.assertEqual(project.projects[0]["end_date"], "2026-12-21")

    #BVA-us04-20: task deadline equal to the updates end date
    def testDeadlineEqualEnd(self):
        tasks = [{"task_id": 1, "project_id": 1, "deadline": "2026-12-20", "status": "To Do"}]
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        project.update_project(1, end_date = "2026-12-20")
        self.assertEqual(project.projects[0]["end_date"], "2026-12-20")

    #BVA-us04-21: the task deadline after the updated end date
    def testDeadlineAfterEnd(self):
        tasks = [{"task_id": 1, "project_id": 1, "deadline": "2026-12-20", "status": "To Do"}]
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        with self.assertRaises(ValueError):
            project.update_project(1, end_date = "2026-12-19")
        self.assertEqual(project.projects[0]["end_date"], "2026-12-29")

    #BVA-us04-22: archiving with 0 unfinished tasks
    def testArchiveZeroUnfinishedTasks(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "Completed"}]
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        project.archive_project(1)
        self.assertEqual(project.projects[0]["status"], "Archived")

    #BVA-us04-23: archiving with one unfisnished task
    def testArchiveOneUnfinishedTask(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "In Progress"}]
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        with self.assertRaises(ValueError):
            project.archive_project(1)
        self.assertEqual(project.projects[0]["status"], "Active")

    #BVA-us04-24: deleting with zero associated tasks
    def testDeleteZeroAssociatedTasks(self):
        tasks = []
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        project.projects[0]["status"] = "Archived"
        result = project.delete_project(1)
        self.assertEqual(result["project_id"], 1)
        self.assertEqual(len(project.projects), 0)

    #BVA-us04-25: deleting with one associated tasks
    def testDeleteOneAssociatedTask(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "Completed"}]
        project = Project(tasks = tasks)
        project.create_project("Software Project", 5000, "2026-12-07", "2026-12-29", "High")
        project.projects[0]["status"] = "Archived"
        with self.assertRaises(ValueError):
            project.delete_project(1)
        self.assertEqual(len(project.projects), 1)

if __name__ == "__main__":
    unittest.main()