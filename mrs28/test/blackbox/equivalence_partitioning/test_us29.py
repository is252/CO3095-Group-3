import unittest

from source import milestone
from source.milestone import Milestone

class testUS29(unittest.TestCase):
    #ep-us-29: testing a valid ilestone creation
    def testValidMilestoneCreation(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        result = milestone.create_milestone(1, "Complete Testing", "Finish testing", "20/12/2026")
        self.assertEqual(result["milestone_id"], 1)
        self.assertEqual(result["project_id"], 1)
        self.assertEqual(result["name"], "Complete Testing")
        self.assertEqual(result["description"], "Finish testing")
        self.assertEqual(result["target_date"], "20/12/2026")
        self.assertEqual(result["status"], "To Do")

    #ep-us29-02: testing an invalid projetc ID type
    def testInvalidProjectIDType(self):
        milestone = Milestone()
        with self.assertRaises(ValueError):
            milestone.create_milestone("abc", "Complete Testing", "Finish testing", "20/12/2026")

    #ep-us29-03: testing a negative project ID
    def testNegativeProjectID(self):
        milestone = Milestone()
        with self.assertRaises(ValueError):
            milestone.create_milestone(-1, "Complete Testing", "Finish testing", "20/12/2026")

    #ep-us29-04: testing a project that doesnt exist
    def testNonexistentProject(self):
        projects = [{"project_id": 1}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(99, "Complete Testing", "Finish testing", "20/12/2026")

    #ep-us29-05: testing an archived project
    def testArchivedProject(self):
        projects = [{"project_id": 1, "status": "Archived", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Complete Testing", "Finish testing", "20/12/2026")

    #ep-us29-06: testing when the milestones name is too short
    def testShortMilestoneName(self):
        projects = [{"project_id": 1, "status": "Archived", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "A", "Finish testing", "20/12/2026")

    #ep-us29-07: testing an empty description
    def testEmptyDescription(self):
        projects = [{"project_id": 1, "status": "Archived", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Complete Testing", "", "20/12/2026")

    #ep-us29-08: testing a duplciate milestone name
    def testDuplicateMilestoneName(self):
        projects = [{"project_id": 1, "status": "Archived", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestones = [{"milestone_id": 1, "project_id": 1, "name": "Complete Design", "description": "Complete the system design", "target_date": "15/12/2026", "status": "To Do"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Complete Design", "Finish another design", "20/12/2026")

    #ep-us29-09: tetsing an invalid target date format
    def testInvalidDateFormat(self):
        projects = [{"project_id": 1, "status": "Archived", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Complete Testing", "Finish testing", "2026-12-20")

    #ep-us29-10: testing a target date thats set before the start of the project
    def testTargetDateBeforeStart(self):
        projects = [{"project_id": 1, "status": "Archived", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Complete Testing", "Finish testing", "01/12/2026")

    #ep-us29-11: testing a valid milestone status update
    def testValidMilestoneStatusUpdate(self):
        milestones = [{"milestone_id": 1, "project_id": 1, "name": "Complete Design", "description": "Complete the system design", "target_date": "15/12/2026", "status": "To Do"}]
        milestone = Milestone(milestones = milestones)
        result = milestone.update_milestone_status(1, "In Progress")
        self.assertEqual(result["status"], "In Progress")
        self.assertEqual(milestones[0]["status"], "In Progress")

    #ep-us29-12: testing an invalid milestone id
    def testInvalidMilestoneID(self):
        milestone = Milestone()
        with self.assertRaises(ValueError):
            milestone.update_milestone_status(-1, "In Progress")

    #ep-us29-13: testing a milestone that odesnt exist
    def testNonexistentMilestone(self):
        milestones = [{"milestone_id": 1, "status": "To Do"}]
        milestone = Milestone(milestones = milestones)
        with self.assertRaises(ValueError):
            milestone.update_milestone_status(99, "In Progress")

    #ep-us29-14: testing an invalid milestone status
    def testInvalidMilestoneStatus(self):
        milestones = [{"milestone_id": 1, "status": "To Do"}]
        milestone = Milestone(milestones = milestones)
        with self.assertRaises(ValueError):
            milestone.update_milestone_status(1, "Unknown")

    #ep-us29-15: testing a finished completed status
    def testCompletedMilestoneStatus(self):
        milestones = [{"milestone_id": 1, "project_id": 1, "name": "Complete Design", "description": "Complete the system design", "target_date": "15/12/2026", "status": "In Progress"}]
        milestone = Milestone(milestones = milestones)
        result = milestone.update_milestone_status(1, "Completed")
        self.assertEqual(result["status"], "Completed")

if __name__ == "__main__":
    unittest.main()