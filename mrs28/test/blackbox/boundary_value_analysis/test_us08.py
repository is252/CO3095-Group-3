import unittest
from source.task import Task

class TestUS08(unittest.TestCase):
    #BVA-us08-01: the task ID is under zero
    def testNegativeTaskID(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.assign_task(-1, 1)

    #BVA-us08-02: the task ID is at zero
    def testZeroTaskID(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.assign_task(0, 1)

    #BVA-us08-03: the task ID is at the minimum
    def testMinimumTaskID(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        result = task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)

    #BVA-us08-04: the task ID is more than the minimum
    def testAboveMinimumTaskID(self):
        tasks = [{"task_id": 2, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        result = task.assign_task(2, 1)
        self.assertEqual(result["assigned_member"], 1)

    #BVA-us08-05: the memberID is under zero
    def testNegativeMemberID(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.assign_task(1, -1)

    #BVA-us08-06: member ID is at zero
    def testZeroMemberID(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.assign_task(1, 0)

    #BVA-us08-07: the member ID is at the minimum
    def testMinimumMemberID(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        result = task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)

    #BVA-us08-08: the member ID is more than the minimum
    def testAboveMinimumMemberID(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 2, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        result = task.assign_task(1, 2)
        self.assertEqual(result["assigned_member"], 2)

    #BVA-us08-09: the workload is just under the capacity
    def testWorkloadBelowCapacity(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}, {"task_id": 2, "project_id": 1, "status": "In Progress", "estimated_hours": 31, "required_skills": ["Python"], "assigned_member": 1}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        result = task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)

    #BVA-us08-10: the workload is at the maximum capacity
    def testWorkloadAtCapacity(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}, {"task_id": 2, "project_id": 1, "status": "In Progress", "estimated_hours": 32, "required_skills": ["Python"], "assigned_member": 1}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        result = task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)

    #BVA-us08-11: workload just more than the capacity
    def testWorkloadAboveCapacity(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}, {"task_id": 2, "project_id": 1, "status": "In Progress", "estimated_hours": 33, "required_skills": ["Python"], "assigned_member": 1}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)
        self.assertEqual(tasks[0]["assigned_member"], None)

    #BVA-us08-12: a low workload value
    def testLowWorkload(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 12, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        result = task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)

    #BVA-us08-13: a mid range workload value
    def testMidRangeWorkload(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 27, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        result = task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)

    #BVA-us08-14: a high workload value
    def testHighWorkload(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 65, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)

    #BVA-us08-15: an empty task list
    def testEmptyTaskList(self):
        tasks = []
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)

    #BVA-us08-16: an empty team member list
    def testEmptyMemberList(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        team_members = []
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)

    #BVA-us08-17: a list that has 2 tasjs
    def testTwoTasks(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 5, "required_skills": ["Python"], "assigned_member": None}, {"task_id": 2, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        result = task.assign_task(2, 1)
        self.assertEqual(result["assigned_member"], 1)
        self.assertEqual(tasks[0]["assigned_member"], None)

    #BVA-us08-18: a list that has 2 team members
    def testTwoTeamMembers(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}, {"member_id": 2, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        result = task.assign_task(1, 2)
        self.assertEqual(result["assigned_member"], 2)

    #BVA-us08-19: 0 skills needed
    def testZeroRequiredSkills(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": [], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        result = task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)

    #BVA-us08-20: 2 skills needed
    def testTwoRequiredSkills(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python", "Testing"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python", "Testing"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        result = task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)

if __name__ == "__main__":
    unittest.main()