import unittest
from source.milestone import Milestone

class testUS29(unittest.TestCase):
    def setUp(self):
        self.projects = [{"project_id": 1, "name": "Software Project", "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}, {"project_id": 2, "name": "Website Project", "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        self.milestones = []
        self.milestone =   Milestone(projects = self.projects, milestones = self.milestones)

    #symtest-us29-01: testing an invalid project ID type
    def testCreateInvalidProjectIDType(self):
        with self.assertRaises(ValueError):
            self.milestone.create_milestone(True, "Design Complete", "Complete the design", "20/12/2026")

    #symtest-us29-02: testing a project ID that isn't a positive number
    def testCreateInvalidProjectID(self):
        with self.assertRaises(ValueError):
            self.milestone.create_milestone(-1, "Design Complete", "Complete the design", "20/12/2026")

    #symtest-us29-03: testing when a project doesn't actually exist
    def testCreateNonExistentProject(self):
        with self.assertRaises(ValueError):
            self.milestone.create_milestone(99, "Design Complete", "Complete the design", "20/12/2026")

    #symtest-us29-04: testing when a project is archived
    def testCreateArchivedProject(self):
        self.projects[0]["status"] = "Archived"
        with self.assertRaises(ValueError):
            self.milestone.create_milestone(1, "Design Complete", "Complete the design", "20/12/2026")

    #symtest-us29-05: testing an invalid name type
    def testCreateInvalidNameType(self):
        with self.assertRaises(ValueError):
            self.milestone.create_milestone(1, 123, "Complete the design", "20/12/2026")

    #symtest-us29-06: testing an invalid name length
    def testCreateInvalidNameLength(self):
        with self.assertRaises(ValueError):
            self.milestone.create_milestone(1, "AB", "Complete the design", "20/12/2026")
        with self.assertRaises(ValueError):
            self.milestone.create_milestone(1, "A" * 101, "Complete the design", "20/12/2026")

    #symtest-us29-07: testing an invalid description type
    def testCreateInvalidDescriptionType(self):
        with self.assertRaises(ValueError):
            self.milestone.create_milestone(1, "Design Complete",123, "20/12/2026")

    #symtest-us29-08: testing an invalid description length
    def testCreateInvalidDescriptionLength(self):
        with self.assertRaises(ValueError):
            self.milestone.create_milestone(1, "Design Complete", "", "20/12/2026")
        with self.assertRaises(ValueError):
            self.milestone.create_milestone(1, "Design Complete", "A" * 501, "20/12/2026")

    #symtest-us29-09: testing a duplicate milestone name
    def testCreateDuplicateName(self):
        self.milestone.create_milestone(1, "Design Complete", "Complete the design", "20/12/2026")
        with self.assertRaises(ValueError):
            self.milestone.create_milestone(1, "design complete", "Another description", "21/12/2026")
        self.assertEqual(len(self.milestones), 1)

    #symtest-us29-10: testing an invalid date format
    def testCreateInvalidDateFormat(self):
        with self.assertRaises(ValueError):
            self.milestone.create_milestone(1, "Design Complete", "Complete the design", "2026-12-20")

    #symtest-us29-11: testing a non canonical date
    def testCreateNonCanonicalDate(self):
        with self.assertRaises(ValueError):
            self.milestone.create_milestone(1, "Design Complete", "Complete the design", "7/12/2026")

    #symtest-us29-12: testing the date before th eproject starts
    def testCreateDateBeforeStart(self):
        with self.assertRaises(ValueError):
            self.milestone.create_milestone(1, "Design Complete", "Complete the design", "06/12/2026")

    #symtest-us29-13: testing when the date finishes after the project
    def testCreateDateAfterEnd(self):
        with self.assertRaises(ValueError):
            self.milestone.create_milestone(1, "Design Complete", "Complete the design", "30/12/2026")

    #symtest-us29-14: testing creating a milestone
    def testCreateSuccessfulMilestone(self):
        result = self.milestone.create_milestone(1, "Design Complete", "Complete the design", "20/12/2026")
        self.assertEqual(result["milestone_id"], 1)
        self.assertEqual(result["project_id"], 1)
        self.assertEqual(result["name"], "Design Complete")
        self.assertEqual(result["description"], "Complete the design")
        self.assertEqual(result["target_date"], "20/12/2026")
        self.assertEqual(result["status"], "To Do")
        self.assertEqual(len(self.milestones), 1)
        self.assertEqual(self.milestones[0], result)

    #symtest-us29-15: testing existing milestones and IDs
    def testCreateMultipleMilestones(self):
        first = self.milestone.create_milestone(1, "Design Complete", "Complete the design", "07/12/2026")
        second = self.milestone.create_milestone(1, "Testing Complete", "Complete the testing", "29/12/2026")
        third = self.milestone.create_milestone(2, "Design Complete", "Complete website design", "20/12/2026")
        self.assertEqual(first["milestone_id"], 1)
        self.assertEqual(second["milestone_id"], 2)
        self.assertEqual(third["milestone_id"], 3)
        self.assertEqual(third["project_id"], 2)
        self.assertEqual(len(self.milestones), 3)

    #symtest-us29-16: testing an invalid milestone ID type
    def testUpdateInvalidMilestoneIDType(self):
        with self.assertRaises(ValueError):
            self.milestone.update_milestone_status(True, "In Progress")

    #symtest-us29-17: testing a milestone ID that isn't a positive number
    def testUpdateInvalidMilestoneID(self):
        with self.assertRaises(ValueError):
            self.milestone.update_milestone_status(0, "In Progress")

    #symtest-us29-18: testing an invalid status
    def testUpdateInvalidStatus(self):
        self.milestone.create_milestone(1, "Design Complete", "Complete the design", "20/12/2026")
        with self.assertRaises(ValueError):
            self.milestone.update_milestone_status(1, "Pending")
        self.assertEqual(self.milestones[0]["status"], "To Do")

    #symtest-us29-19: testing when a milestone doesn't exist
    def testUpdateNonExistentMilestone(self):
        self.milestone.create_milestone(1, "Design Complete", "Complete the design", "20/12/2026")
        with self.assertRaises(ValueError):
            self.milestone.update_milestone_status(99, "In Progress")

    #symtest-us29-20: testing a successful update
    def testUpdateSuccessfulStatus(self):
        self.milestone.create_milestone(1, "Design Complete", "Complete the design", "20/12/2026")
        self.milestone.create_milestone(1, "Testing Complete", "Complete the testing", "25/12/2026")
        result = self.milestone.update_milestone_status(2, "In Progress")
        self.assertEqual(result["milestone_id"], 2)
        self.assertEqual(result["status"], "In Progress")
        result = self.milestone.update_milestone_status(2, "Completed")
        self.assertEqual(result["status"], "Completed")
        self.assertEqual(self.milestones[1]["status"], "Completed")
        self.assertEqual(self.milestones[0]["status"], "To Do")
        self.assertEqual(len(self.milestones), 2)

if __name__ == "__main__":
    unittest.main()