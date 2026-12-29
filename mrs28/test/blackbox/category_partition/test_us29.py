import unittest

from source import milestone
from source.milestone import Milestone

class TestUS29(unittest.TestCase):
    def setUp(self):
        self.projects = [{"project_id": 1, "name": "Software Project", "start_date": "07/12/2026", "end_date": "29/12/2026", "status": "Active"}, {"project_id": 2, "name": "Archived Project", "start_date": "07/12/2026", "end_date": "29/12/2026", "status": "Archived"}]
        self.milestones = [{"milestone_id": 1, "project_id": 1, "name": "Complete Design", "description": "Complete the system design", "target_date": "15/12/2026", "status": "To Do"}]

    #catpart-us29-01: an invalid project ID
    def testInvalidProjectID(self):
        milestone = Milestone(projects = self.projects, milestones = self.milestones)
        with self.assertRaises(ValueError):
            milestone.create_milestone(-1, "Complete Testing", "Finish testing", "20/12/2026")

    #catpart-us29-02: testing a project that doesn't exist
    def testNonexistentProject(self):
        milestone = Milestone(projects = self.projects, milestones = self.milestones)
        with self.assertRaises(ValueError):
            milestone.create_milestone(99, "Complete Testing", "Finish testing", "20/12/2026")

    #catpart-us29-03: testing a project thats archived
    def testArchivedProject(self):
        milestone = Milestone(projects = self.projects, milestones = self.milestones)
        with self.assertRaises(ValueError):
            milestone.create_milestone(2, "Complete Testing", "Finish testing", "20/12/2026")

    #catpart-us29-04: testing when the milestone name is less than the minimum length
    def testShortMilestoneNae(self):
        milestone = Milestone(projects = self.projects, milestones = self.milestones)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "AB", "Finish testing", "20/12/2026")

    #catpart-us29-05: testing when a milestone has a duplicate name
    def testDuplicateMilestoneName(self):
        milestone = Milestone(projects = self.projects, milestones = self.milestones)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Complete Design", "Finish the design", "20/12/2026")

    #catpart-us29-06: testing when the description is empty
    def testEmptyDescription(self):
        milestone = Milestone(projects = self.projects, milestones = self.milestones)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Complete Testing", "", "20/12/2026")

    #catpart-us29-07: testing when the target date is in the wrong format
    def testInvalidTargetDateFormat(self):
        milestone = Milestone(projects = self.projects, milestones = self.milestones)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Complete Testing", "Finish testing", "2026-12-20")

    #catpart-us29-08: testing when the target date is befroe the start of the project
    def testTargetDateBeforeProjectStart(self):
        milestone = Milestone(projects = self.projects, milestones = self.milestones)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Complete Testing", "Finish testing", "06/12/2026")

    #catpart-us29-09: testing when the target date is after the project is finished
    def testTargetDateAfterProjectEnd(self):
        milestone = Milestone(projects = self.projects, milestones = self.milestones)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Complete Testing", "Finish testing", "30/12/2026")

    #catpart-us29-10: testing a valid milestone creation
    def testValidMilestoneCreation(self):
        milestone = Milestone(projects = self.projects, milestones = self.milestones)
        result = milestone.create_milestone(1, "Complete Testing", "Finish testing", "20/12/2026")
        self.assertEqual(result["milestone_id"], 2)
        self.assertEqual(result["project_id"], 1)
        self.assertEqual(result["name"], "Complete Testing")
        self.assertEqual(result["description"], "Finish testing")
        self.assertEqual(result["target_date"], "20/12/2026")
        self.assertEqual(result["status"], "To Do")
        self.assertIn(result, self.milestones)

    #catpart-us29-11: testing when the milestone ID is invalid
    def testInvalidMilestoneID(self):
        milestone = Milestone(projects = self.projects, milestones = self.milestones)
        with self.assertRaises(ValueError):
            milestone.update_milestone_status(-1, "In Progress")

    #catpart-us29-12: testing when the milestone ID doesn't exist
    def testNonexistentMilestoneID(self):
        milestone = Milestone(projects = self.projects, milestones = self.milestones)
        with self.assertRaises(ValueError):
            milestone.update_milestone_status(99, "In Progress")

    #catpart-us29-13: testing an invalid status
    def testInvalidStatus(self):
        milestone = Milestone(projects = self.projects, milestones = self.milestones)
        with self.assertRaises(ValueError):
            milestone.update_milestone_status(1, "Uknown")

    #catpart-us29-14: testing a valid update to the in progress stage
    def testValidInProgressUpdate(self):
        milestone = Milestone(projects = self.projects, milestones = self.milestones)
        result = milestone.update_milestone_status(1, "In Progress")
        self.assertEqual(result["status"], "In Progress")
        self.assertEqual(result["milestone_id"], 1)
        self.assertEqual(self.milestones[0]["status"], "In Progress")

    #catpart-us29-15: testing a valid update to the completed stage
    def testValidCompletedUpdate(self):
        milestone = Milestone(projects = self.projects, milestones = self.milestones)
        result = milestone.update_milestone_status(1, "Completed")
        self.assertEqual(result["status"], "Completed")
        self.assertEqual(result["milestone_id"], 1)
        self.assertEqual(self.milestones[0]["status"], "Completed")

if __name__ == "__main__":
    unittest.main()