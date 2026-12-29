import unittest

from source import milestone
from source.milestone import Milestone

class TestUS29(unittest.TestCase):
    #bt-us29-01: testing the true branch of an invalid project ID
    def testInvalidProjectID(self):
        milestone = Milestone()
        with self.assertRaises(ValueError):
            milestone.create_milestone(-1, "Complete Design", "Finish the design", "20/12/2026")

    #bt-us29-02: testing the branches when a project can't be found
    def testNonexistentProject(self):
        projects = [{"project_id": 1, "status": "Active"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(99, "Complete Design", "Finish the design", "20/12/2026")

    #bt-us29-03: testing the true branch of an inactive project
    def testInactiveProject(self):
        projects = [{"project_id": 1, "status": "Archived"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Complete Design", "Finish the design", "20/12/2026")

    #bt-us29-04: testing the true branch of an invali name type
    def testInvalidNameType(self):
        projects = [{"project_id": 1, "status": "Active"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, 123, "Finish the design", "20/12/2026")

    #bt-us29-05: testing the true branch of an invalid name length
    def testInvalidNameLength(self):
        projects = [{"project_id": 1, "status": "Active"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "AB", "Finish the design", "20/12/2026")

    #bt-us29-06: testing the true branch of an invalid description type
    def testInvalidDescriptionType(self):
        projects = [{"project_id": 1, "status": "Active"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Complete Design", 123, "20/12/2026")

    #bt-us29-07: testing the true branch of an invalid description length
    def testInvalidDescriptionLength(self):
        projects = [{"project_id": 1, "status": "Active"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Complete Design", "", "20/12/2026")

    #bt-us29-08: testing the true branch of a duplicate milestone milestaone name
    def testDuplicateMilestoneName(self):
        projects = [{"project_id": 1, "status": "Active"}]
        milestones = [{"milestone_id": 1, "project_id": 1, "name": "Complete Design"}]
        milestone = Milestone(projects = projects, milestones = milestones)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Complete Design", "Finish the design", "20/12/2026")

    #bt-us29-09: testing the true brnahc of an incrroect date format
    def testInvalidDateFormat(self):
        projects = [{"project_id": 1, "status": "Active"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Complete Design", "Finish the design", "9/12/2026")

    #bt-us29-10: testing the true branch of a date set beofre the project starts
    def testDateBeforeProject(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Complete Design", "Finish the design", "06/12/2026")

    #bt-us29-11: testing the true branch of a date set after the project finished
    def testDateAfterProject(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Complete Design", "Finish the design", "30/12/2026")

    #bt-us29-12: testing successful creation without using any existing milestones
    def testFirstMilestone(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        result = milestone.create_milestone(1, "Complete Design", "Finish the design", "20/12/2026")
        self.assertEqual(result["milestone_id"], 1)
        self.assertEqual(result["status"], "To Do")

    #bt-us29-13: testing both branches of the milestone ID generation
    def testExistingMilestones(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestones = [{"milestone_id": 3, "project_id": 1, "name": "Complete Design"}, {"milestone_id": 1, "project_id": 2, "name": "Complete Testing"}]
        milestone = Milestone(projects = projects, milestones = milestones)
        result = milestone.create_milestone(1, "Complete Testing", "Finish the testing", "20/12/2026")
        self.assertEqual(result["milestone_id"], 4)
        self.assertEqual(result["project_id"], 1)
        self.assertEqual(result["status"], "To Do")

    #bt-us29-14: testing the true branch of an invalid milestone ID
    def testInvalidMilestoneID(self):
        milestone = Milestone()
        with self.assertRaises(ValueError):
            milestone.update_milestone_status(-1, "In Progress")

    #bt-us29-15: testing the true branch of an invalid status
    def testInvalidStatus(self):
        milestone = Milestone()
        with self.assertRaises(ValueError):
            milestone.update_milestone_status(1, "Unknown")

    #bt-us29-16: testing when a milestine isn't found
    def testNonexistentMilestone(self):
        milestones = [{"milestone_id": 1, "status": "To DO"}]
        milestone = Milestone(milestones = milestones)
        with self.assertRaises(ValueError):
            milestone.update_milestone_status(99, "In Progress")

    #bt-us29-17: testing the branches of a successful status update
    def testSuccessfulStatusUpdate(self):
        milestones = [{"milestone_id": 1, "status": "To DO"}]
        milestone = Milestone(milestones = milestones)
        result = milestone.update_milestone_status(1, "In Progress")
        self.assertEqual(result["status"], "In Progress")

if __name__ == "__main__":
    unittest.main()