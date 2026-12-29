import unittest
from source.milestone import Milestone

class TestUS29(unittest.TestCase):
    #st-us29-01: testing an invalid project ID
    def testInvalidProjectID(self):
        milestone = Milestone()
        with self.assertRaises(ValueError):
            milestone.create_milestone(-1, "Complete Testing", "Finish testing", "20/12/2026")

    #st-us29-02: testing a project that doesn't exist
    def testNonexistentProject(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(99, "Complete Testing", "Finish testing", "20/12/2026")

    #st-us29-03: testing an archived project
    def testArchivedProject(self):
        projects = [{"project_id": 1, "status": "Archived", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Complete Testing", "Finish testing", "20/12/2026")

    #st-us29-04: testing an invalid name type
    def testInvalidNameType(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, 123, "Finish testing", "20/12/2026")

    #st-us29-05: testing an invalid name length
    def testInvalidNameLength(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "AB", "Finish testing", "20/12/2026")

    #st-us29-06: testing an invalid description type
    def testInvalidDescriptionType(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Complete Testing", 123, "20/12/2026")

    #st-us29-07: testing an invalid description length
    def testInvalidDescriptionLength(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Complete Testing", "", "20/12/2026")

    #st-us29-08: tetsing a milestone that has a duplciate name
    def testDuplicateMilestoneName(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestones = [{"milestone_id": 1, "project_id": 1, "name": "Complete Design", "description": "Complete the system design", "target_date": "15/12/2026", "status": "To Do"}]
        milestone = Milestone(projects = projects, milestones = milestones)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Complete Design", "Finish design", "20/12/2026")

    #st-us29-09: tetsing a date thats in the wrong format
    def testInvalidDateFormat(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Complete Testing", "Finish testing", "8/12/2026")

    #st-us29-10: testing a date thats before the start of the project
    def testDateBeforeTheProjectStarts(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Complete Testing", "Finish testing", "06/12/2026")

    #st-us29-11: testing a date thats after the end of the project
    def testDateAfterTheProjectFinishes(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Complete Testing", "Finish testing", "30/12/2026")

    #st-us29-12: testing a successful milestone creation
    def testSuccessfulMilestoneCreation(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestones = [{"milestone_id": 1, "project_id": 1, "name": "Complete Design", "description": "Complete the system design", "target_date": "15/12/2026", "status": "To Do"}]
        milestone = Milestone(projects = projects, milestones = milestones)
        result = milestone.create_milestone(1, "Complete Testing", "Finish testing", "20/12/2026")
        expected = {"milestone_id": 2, "project_id": 1, "name": "Complete Testing", "description": "Finish testing", "target_date": "20/12/2026", "status": "To Do"}
        self.assertEqual(result, expected)
        self.assertIn(expected, milestones)

    #st-us29-13: testing an invalid milestone ID
    def testInvalidMilestoneID(self):
        milestones = [{"milestone_id": 1, "status": "To Do"}]
        milestone = Milestone(milestones = milestones)
        with self.assertRaises(ValueError):
            milestone.update_milestone_status(-1, "In Progress")

    #st-us29-14; testing an invalid milestone status
    def testInvalidMilestoneStatus(self):
        milestones = [{"milestone_id": 1, "status": "To Do"}]
        milestone = Milestone(milestones = milestones)
        with self.assertRaises(ValueError):
            milestone.update_milestone_status(1, "Unknown")

    #st-us29-15: tetsing a milestone that doesnt exist
    def testNonexistentMilestone(self):
        milestones = [{"milestone_id": 1, "status": "To Do"}]
        milestone = Milestone(milestones = milestones)
        with self.assertRaises(ValueError):
            milestone.update_milestone_status(99, "In Progress")

    #st-us29-16: testing a successful milestone update
    def testSuccessfulMilestoneUpdate(self):
        milestones = [{"milestone_id": 1, "project_id": 1, "name": "Complete Design", "description": "Complete the system design", "target_date": "15/12/2026", "status": "To Do"}]
        milestone = Milestone(milestones = milestones)
        result = milestone.update_milestone_status(1, "In Progress")
        expected = {"milestone_id": 1, "project_id": 1, "name": "Complete Design", "description": "Complete the system design", "target_date": "15/12/2026", "status": "In Progress"}
        self.assertEqual(result, expected)
        self.assertEqual(milestones[0], expected)

if __name__ == "__main__":
    unittest.main()