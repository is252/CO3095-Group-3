import unittest
from source.milestone import Milestone

class TestUS29(unittest.TestCase):
    #lt-us29-01: testing 0 project iterations
    def test0Projects(self):
        projects = []
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "New Milestone", "Finish testing", "20/12/2026")

    #lt-us29-02: testing 0 milestone iterations
    def test0Milestones(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestones = []
        milestone = Milestone(projects = projects, milestones = milestones)
        with self.assertRaises(ValueError):
            milestone.update_milestone_status(1, "Completed")
        result = milestone.create_milestone(1, "New Milestone", "Finish testing", "20/12/2026")
        self.assertEqual(result["milestone_id"], 1)

    #lt-us29-03: testing 1 milestone iteration
    def test1Milestone(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestones = [{"milestone_id": 1, "project_id": 1, "name": "Milestone One", "status": "To Do"}]
        milestone = Milestone(projects = projects, milestones = milestones)
        result = milestone.create_milestone(1, "New Milestone", "Finish testing", "20/12/2026")
        self.assertEqual(result["milestone_id"], 2)
        result = milestone.update_milestone_status(1, "Completed")
        self.assertEqual(result["status"], "Completed")

    #lt-us29-04: testing 2 milestone iterations
    def test2Milestones(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestones = [{"milestone_id": 1, "project_id": 1, "name": "Milestone One", "status": "To Do"}, {"milestone_id": 2, "project_id": 1, "name": "Milestone Two", "status": "To Do"}]
        milestone = Milestone(projects = projects, milestones = milestones)
        result = milestone.create_milestone(1, "New Milestone", "Finish testing", "20/12/2026")
        self.assertEqual(result["milestone_id"], 3)
        result = milestone.update_milestone_status(2, "Completed")
        self.assertEqual(result["status"], "Completed")

    #lt-us29-05: testing multiple iterations
    def testMultipleMilestones(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestones = [{"milestone_id": 1, "project_id": 1, "name": "Milestone One", "status": "To Do"},
                      {"milestone_id": 2, "project_id": 1, "name": "Milestone Two", "status": "To Do"},
                      {"milestone_id": 3, "project_id": 1, "name": "Milestone Three", "status": "To Do"}]
        milestone = Milestone(projects = projects, milestones = milestones)
        result = milestone.create_milestone(1, "New Milestone", "Finish testing", "20/12/2026")
        self.assertEqual(result["milestone_id"], 4)
        result = milestone.update_milestone_status(3, "Completed")
        self.assertEqual(result["status"], "Completed")

    #lt-us29-06: testing 2 project ierations
    def test2Projects(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}, {"project_id": 2, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        result = milestone.create_milestone(2, "New Milestone", "Finish testing", "20/12/2026")
        self.assertEqual(result["project_id"], 2)

    #lt-us29-07: tetsing multiple project iterations
    def testMultipleProjects(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}, {"project_id": 2, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"},             {"project_id": 3, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        result = milestone.create_milestone(3, "New Milestone", "Finish testing", "20/12/2026")
        self.assertEqual(result["project_id"], 3)

if __name__ == "__main__":
    unittest.main()
