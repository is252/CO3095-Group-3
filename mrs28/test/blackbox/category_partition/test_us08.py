import unittest
from source.task import Task

class TestUS08(unittest.TestCase):
    #catpart-us08-01: negative task ID
    def testNegativeTaskID(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task(-1, 1)
        self.assertIsNone(tasks[0]["assigned_member"])

    #catpart-us08-02: invalid task ID type
    def testInvalidTaskIDType(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task("1", 1)
        self.assertIsNone(tasks[0]["assigned_member"])

    #catpart-us08-03: boolean task ID
    def testBooleanTaskID(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task(True, 1)
        self.assertIsNone(tasks[0]["assigned_member"])

    #catpart-us08-04: Nonexistent task ID
    def testNonexistentTaskID(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task(2, 1)
        self.assertIsNone(tasks[0]["assigned_member"])

    #catpart-us08-05:negative member ID
    def testNegativeMemberID(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task(1, -1)
        self.assertIsNone(tasks[0]["assigned_member"])

    #catpart-us08-06: invalid member ID type
    def testInvalidMemberIDType(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task(1, "1")
        self.assertIsNone(tasks[0]["assigned_member"])

    #catpart-us08-07: boolean member ID
    def testBooleanMemberID(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task(1, True)
        self.assertIsNone(tasks[0]["assigned_member"])

    #catpart-us08-08: a member ID that doesn't exist
    def testNonExistentMemberID(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 2)
        self.assertIsNone(tasks[0]["assigned_member"])

    #catpart-us08-09: Member that doesn't belong to the project
    def testIncorrectProjectMembership(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [2], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)
        self.assertIsNone(tasks[0]["assigned_member"])

    #catpart-us08-10: an unavialble member
    def testUnavailableMember(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": False, "skills": ["Python"],"available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)
        self.assertIsNone(tasks[0]["assigned_member"])

    #catpart-us08-11: in progress task
    def testInProgressTask(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "In Progress", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        result = task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)
        self.assertEqual(result["status"], "In Progress")
        self.assertEqual(tasks[0]["assigned_member"], 1)

    #catpart-us08-12: a completed task
    def testCompletedTask(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "Completed", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)
        self.assertIsNone(tasks[0]["assigned_member"])

    #catpart-us08-13: a task thats already assigned
    def testAlreadyAssignedTask(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": 2}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40},{"member_id": 2, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)
        self.assertEqual(tasks[0]["assigned_member"], 2)

    #catpart-us08-14: no required skills
    def testNoRequiredSkills(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": [], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        result = task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)
        self.assertEqual(tasks[0]["assigned_member"], 1)

    #catpart-us08-15: member is missing the rquired skills
    def testMissingRequiredSkills(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Java"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)
        self.assertIsNone(tasks[0]["assigned_member"])

    #catpart-us08-16: the workload is more than the capacity
    def testWorkloadExceedsCapacity(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 41, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)
        self.assertIsNone(tasks[0]["assigned_member"])

    #catpart-us08-17: an existing unfinsihed workloads
    def testExistingUnfinishedWorkload(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}, {"task_id": 2, "project_id": 1, "status": "In Progress", "estimated_hours": 20, "required_skills": ["Python"], "assigned_member": 1}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        result = task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)
        self.assertEqual(tasks[0]["assigned_member"], 1)
        self.assertEqual(tasks[1]["assigned_member"], 1)

    #catpart-us08-18: any existing completed workload
    def testExistingCompletedWorkload(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}, {"task_id": 2, "project_id": 1, "status": "Completed", "estimated_hours": 35, "required_skills": ["Python"], "assigned_member": 1}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        result = task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)
        self.assertEqual(tasks[0]["assigned_member"], 1)
        self.assertEqual(tasks[1]["status"], "Completed")

    #catpart-us08-19: a valid task assignment
    def testValidAssignment(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        result = task.assign_task(1, 1)
        self.assertEqual(result["task_id"], 1)
        self.assertEqual(result["assigned_member"], 1)
        self.assertEqual(result["status"], "To Do")
        self.assertEqual(tasks[0]["assigned_member"], 1)

if __name__ == "__main__":
    unittest.main()
