import unittest

from source import milestone
from source.milestone import Milestone

class TestUS29(unittest.TestCase):
    #ct-us29-01: testing an invalid project ID type and value
    def testInvalidProjectID(self):
        milestone = Milestone()
        with self.assertRaises(ValueError):
            milestone.create_milestone("1", "Design", "Design stage", "15/01/2026")
        with self.assertRaises(ValueError):
            milestone.create_milestone(0, "Design", "Design stage", "15/01/2026")

    #ct-us29-02: testing when the project isn't found
    def testProjectNotFound(self):
        projects = [{"project_id": 2, "status": "Active"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Design", "Design stage", "15/01/2026")

    #ct-us29-03: testing a project thats not active
    def testInactiveProject(self):
        projects = [{"project_id": 1, "status": "Completed"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Design", "Design stage", "15/01/2026")

    #ct-us29-04: testing an invalid name type
    def testInvalidNameType(self):
        projects = [{"project_id": 1, "status": "Active"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, 123, "Design stage", "15/01/2026")

    #ct-us29-05: testing an invalid name length
    def testInvalidNameLength(self):
        projects = [{"project_id": 1, "status": "Active"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "AB", "Design stage", "15/01/2026")
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "A" * 101, "Design stage", "15/01/2026")

    #ct-us29-06: testing invalid description conditions
    def testInvalidDescription(self):
        projects = [{"project_id": 1, "status": "Active"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Design", 123, "15/01/2026")
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Design", "", "15/01/2026")
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Design", "A" * 501, "15/01/2026")

    #ct-us29-07: testing a duplicate milestone name
    def testDuplicateMilestoneName(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "01/01/2026", "end_date": "31/01/2026"}]
        milestones = [{"milestone_id": 1, "project_id": 1, "name": "Design"}]
        milestone = Milestone(projects = projects, milestones = milestones)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Design", "Design stage", "15/01/2026")

    #ct-us29-08: testing an invalid date and date format
    def testInvalidDateFormat(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "01/01/2026", "end_date": "31/01/2026"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Design", "Design stage", "Invalid")
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Design", "Design stage", "5/01/2026")

    #ct-us29-09: testing a date thats out of the project timeframe
    def testDateOutsideProjectTimeframe(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "01/01/2026", "end_date": "31/01/2026"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Design", "Design stage", "31/12/2025")
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Design", "Design stage", "01/02/2026")

    #ct-us29-10: testing a valid creation and ID generation outcomes
    def testValidMilestoneCreation(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "01/01/2026", "end_date": "31/01/2026"}]
        milestones = [{"milestone_id": 2, "project_id": 2, "name": "Design"}, {"milestone_id": 1, "project_id": 1, "name": "Planning"}]
        milestone = Milestone(projects = projects, milestones = milestones)
        result = milestone.create_milestone(1, "Design", "Design stage", "15/01/2026")
        self.assertEqual(result["milestone_id"], 3)
        self.assertEqual(result["project_id"], 1)
        self.assertEqual(result["name"], "Design")
        self.assertEqual(result["status"], "To Do")
        self.assertIn(result, milestones)

    #ct-us29-11: testing an invalid milestone ID type and value
    def testInvalidMilestoneID(self):
        milestone = Milestone()
        with self.assertRaises(ValueError):
            milestone.update_milestone_status("1", "Completed")
        with self.assertRaises(ValueError):
            milestone.update_milestone_status(0, "Completed")

    #ct-us29-12: testing an invalid status
    def testInvalidStatus(self):
        milestone = Milestone()
        with self.assertRaises(ValueError):
            milestone.update_milestone_status(1, "Invalid")

    #ct-us29-13: testing when the milestone isn't found
    def testMilestoneIsntFound(self):
        milestones = [{"milestone_id": 2, "status": "To Do"}]
        milestone = Milestone(milestones = milestones)
        with self.assertRaises(ValueError):
            milestone.update_milestone_status(1, "Completed")

    #ct-us29-14: testing a valid milestone status update
    def testValidStatusUpdate(self):
        milestones = [{"milestone_id": 1, "project_id": 2, "status": "To Do"}]
        milestone = Milestone(milestones = milestones)
        result = milestone.update_milestone_status(1, "Completed")
        self.assertEqual(result["status"], "Completed")
        self.assertEqual(milestones[0]["status"], "Completed")

if __name__ == "__main__":
    unittest.main()