import unittest
from source.task import Task

class TestUs08(unittest.TestCase):
    def setUp(self):
        self.tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        self.team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        self.task = Task(self.tasks, self.team_members)

    #symtest-us08-01: testing an invalid task ID ty[e
    def testInvalidTaskIDType(self):
         with self.assertRaises(ValueError):
             self.task.assign_task(True, 1)

    #symtest-us08-02: testing the task ID not being a positive number
    def testInvalidTaskID(self):
         with self.assertRaises(ValueError):
             self.task.assign_task(-1, 1)

    #symtest-us08-03: tetsing an invalid memnber ID type
    def testInvalidMemberIDType(self):
        with self.assertRaises(ValueError):
            self.task.assign_task(1, True)

    #symtest-us08-04: testing the member id not being a positive number
    def testInvalidMemberID(self):
        with self.assertRaises(ValueError):
            self.task.assign_task(1, -1)

    #symtest-us08-05: testing when the task doesnt actually exist
    def testNonexistentTask(self):
        with self.assertRaises(ValueError):
            self.task.assign_task(99, 1)

    #symtest-us08-06: testing when the member doesnt exist
    def testNonExistentMember(self):
        with self.assertRaises(ValueError):
            self.task.assign_task(1, 99)

    #symtest-us08-07: testing when the member is on another project
    def testInvalidProjectMembership(self):
        self.team_members[0]["project_ids"] = [2]
        with self.assertRaises(ValueError):
            self.task.assign_task(1, 1)
        self.assertEqual(self.tasks[0]["assigned_member"], None)

    #symtest-us08-08: testing when a member isn't available
    def testUnavailableMember(self):
        self.team_members[0]["available"] = False
        with self.assertRaises(ValueError):
            self.task.assign_task(1, 1)
        self.assertEqual(self.tasks[0]["assigned_member"], None)

    #symtest-us08-09: testing when the task is finished
    def testCompletedTask(self):
        self.tasks[0]["status"] = "Completed"
        with self.assertRaises(ValueError):
            self.task.assign_task(1, 1)
        self.assertEqual(self.tasks[0]["assigned_member"], None)

    #symtest-us08-10: testing when the task is already assigned
    def testAlreadyAssignedTask(self):
        self.tasks[0]["assigned_member"] = 2
        with self.assertRaises(ValueError):
            self.task.assign_task(1, 1)
        self.assertEqual(self.tasks[0]["assigned_member"], 2)

    #symtest-us08-11: when the member doesnt have the skills needed
    def testMissingRequiredSkill(self):
        self.tasks[0]["required_skills"] = ["Python", "SQL"]
        with self.assertRaises(ValueError):
            self.task.assign_task(1, 1)
        self.assertEqual(self.tasks[0]["assigned_member"], None)

    #symtest-us08-11: testing when there arent any skills needed
    def testNoRequiredSkills(self):
        self.tasks[0]["required_skills"] = []
        self.team_members[0]["skills"] = []
        result = self.task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)
        self.assertEqual(self.tasks[0]["assigned_member"], 1)

    #symtest-us08-13: testing when the workload is more that the capacity
    def testWorkloadExceedsCapacity(self):
        self.tasks.append({"task_id": 2, "project_id": 1, "status": "In Progress", "estimated_hours": 33, "required_skills": ["Python"], "assigned_member": 1})
        with self.assertRaises(ValueError):
            self.task.assign_task(1, 1)
        self.assertEqual(self.tasks[0]["assigned_member"], None)

    #symtest-us08-14: testing when the workload equals the capacity
    def testWorkloadEqualCapacity(self):
        self.tasks.append({"task_id": 2, "project_id": 1, "status": "In Progress", "estimated_hours": 32, "required_skills": ["Python"], "assigned_member": 1})
        result = self.task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)
        self.assertEqual(self.tasks[0]["assigned_member"], 1)

    #symtest-us08-15: when the finished workload is excluded
    def testCompletedWorkloadExcluded(self):
        self.tasks.append({"task_id": 2, "project_id": 1, "status": "Completed", "estimated_hours": 40, "required_skills": ["Python"], "assigned_member": 1})
        result = self.task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)
        self.assertEqual(self.tasks[1]["status"], "Completed")

    #symtest-us08-16: testing a successful task assignment
    def testSuccessfulTaskAssignment(self):
        self.tasks[0]["required_skills"] = ["Python", "SQL"]
        self.team_members[0]["skills"] = ["Python", "SQL"]
        result = self.task.assign_task(1, 1)
        self.assertEqual(result["task_id"], 1)
        self.assertEqual(result["project_id"], 1)
        self.assertEqual(result["assigned_member"], 1)
        self.assertEqual(result["status"], "To Do")
        self.assertEqual(result["estimated_hours"], 8)
        self.assertEqual(self.tasks[0], result)

if __name__ == "__main__":
    unittest.main()