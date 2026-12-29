import unittest
from typing import cast

from source.milestone import Milestone

class TestUS29(unittest.TestCase):
    #bva-us29-01: testing a project with an ID of 0
    def testProjectIDOf0(self):
        milestone = Milestone()
        with self.assertRaises(ValueError):
            milestone.create_milestone(0, "Complete Testing", "Finish testing", "20/12/2026")

    #bva-us29-02: testing a project with an ID of 1
    def testProjectIDOf1(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        result = milestone.create_milestone(1, "Complete Testing", "Finish testing", "20/12/2026")
        self.assertEqual(result["project_id"], 1)

    #bva-us29-03: testing a milestone name with a length of 2
    def testNameLengthOf2(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "AB", "Finish testing", "20/12/2026")

    #bva-us29-04: testing a milestone name with a length of 3
    def testNameLengthOf3(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        result = milestone.create_milestone(1, "ABC", "Finish testing", "20/12/2026")
        self.assertEqual(result["name"], "ABC")

    #bva-us29-05: testing a milestone with a length of 100
    def testNameLengthOf100(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        result = milestone.create_milestone(1, "A" * 100, "Finish testing", "20/12/2026")
        self.assertEqual(result["name"], "A" * 100)

    #bva-us29-06: testing a milestone with a name length of 101
    def testNameLengthOf101(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "A" * 101, "Finish testing", "20/12/2026")

    #bva-us29-07: testing a description with a length of 0
    def testDescriptionLengthOf0(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Complete Testing", "", "20/12/2026")

    #bva-us29-08: testing a description with a length of 1
    def testDescriptionLengthOf1(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        result = milestone.create_milestone(1, "Complete Testing", "A", "20/12/2026")
        self.assertEqual(result["description"], "A")

    #bva-us29-09: testing a description with a length of 500
    def testDescriptionOf500(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        result = milestone.create_milestone(1, "Complete Testing", "A" * 500, "20/12/2026")
        self.assertEqual(result["description"], "A" * 500)

    #bva-us29-10: testing a description with a length of 501
    def testDescriptionLengthOf501(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Complete Testing", "A" * 501, "20/12/2026")

    #bva-us29-11: testing a target date the day before the projects starts
    def testTargetDateBeforeStart(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Complete Testing", "Finish testing", "06/12/2026")

    #bva-us29-12: testing a target date with the same date as the start of the project
    def testTargetDateAtStart(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        result = milestone.create_milestone(1, "Complete Testing", "Finish testing", "07/12/2026")
        self.assertEqual(result["target_date"], "07/12/2026")

    #bva-us29-13: testing a target date thats the same as the end date of a project
    def testTargetDateAtEnd(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        result = milestone.create_milestone(1, "Complete Testing", "Finish testing", "29/12/2026")
        self.assertEqual(result["target_date"], "29/12/2026")
    #bva-us29-14: testing a target date the day after the project finished
    def testTargetDateAfterEnd(self):
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects = projects)
        with self.assertRaises(ValueError):
            milestone.create_milestone(1, "Complete Testing", "Finish testing", "30/12/2026")

    #bva-us29-15: testing a milestone with an ID of 0
    def testMilestoneIDOf0(self):
        milestone = Milestone()
        with self.assertRaises(ValueError):
            milestone.update_milestone_status(0, "In Progress")

    #bva-us29-16; testing a milestne with an ID of 1
    def testMilestoneIDOf1(self):
        milestones = [{"milestone_id": 1, "project_id": 1, "name": "Complete Design", "description": "Complete the system design", "target_date": "15/12/2026", "status": "To Do"}]
        milestone = Milestone(milestones = milestones)
        result = milestone.update_milestone_status(1, "In Progress")
        self.assertEqual(result["milestone_id"], 1)
        self.assertEqual(result["status"], "In Progress")

if __name__ == "__main__":
    unittest.main()