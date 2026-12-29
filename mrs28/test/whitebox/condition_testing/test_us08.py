import unittest
from source.task import Task

class TestUS08(unittest.TestCase):
    #CT-us08-01: C1 true
    def testBooleanTaskID(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.assign_task(True, 1)

    #CT-us08-02: C1 false, C2 true
    def testInvalidTaskIDType(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.assign_task("1", 1)

    #CT08-us08-03: C1 false, C2 false, C3 false
    def testNegativeTaskID(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.assign_task(-1, 1)

    #CT-us08-04: C4 true
    def testBooleanMemberID(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.assign_task(1, True)

    #CT-us08-05: C4 false, C5 true
    def testInvalidMemberIDType(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.assign_task(1, "1")

    #CT-us08-06: C4 false, C5 false, C6 false
    def testNegativeMemberID(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.assign_task(1, -1)

    #CT-us08-07:C7 false, C8 true
    def testNonexistentTask(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.assign_task(2, 1)
        self.assertEqual(tasks[0]["assigned_member"], None)

    #CT-us08-08: C9 false, C10 true
    def testNonexistentMember(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 2)
        self.assertEqual(tasks[0]["assigned_member"], None)

    #CT-us08-09: C11 true
    def testIncorrectProjectMembership(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [2], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)
        self.assertEqual(tasks[0]["assigned_member"], None)

    #CT-us08-10: C12 true
    def testUnavailableMember(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": False, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)
        self.assertEqual(tasks[0]["assigned_member"], None)

    #CT-us08-11: C13 true
    def testCompletedTask(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "Completed", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)
        self.assertEqual(tasks[0]["assigned_member"], None)

    #CT-us08-12: C14 true
    def testAlreadyAssignedTask(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": 1}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)
        self.assertEqual(tasks[0]["assigned_member"], 1)

    #CT-us08-13: C15 true
    def testMissingRequiredSkill(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Java"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)
        self.assertEqual(tasks[0]["assigned_member"], None)

    #CT-us08-14: C16 true, C17 true, C18 false
    def testExistingUnfinishedWorkload(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}, {"task_id": 2, "project_id": 1, "status": "In Progress", "estimated_hours": 20, "required_skills": ["Python"], "assigned_member": 1}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        result = task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)
        self.assertEqual(tasks[0]["assigned_member"], 1)

    #CT-us08-15: C16 true, C17 false
    def testExistingCompletedWorkload(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}, {"task_id": 2, "project_id": 1, "status": "Completed", "estimated_hours": 35, "required_skills": ["Python"], "assigned_member": 1}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        result = task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)
        self.assertEqual(tasks[1]["status"], "Completed")

    #CT-us08-16: C18 true
    def testWorkloadExceedsCapacity(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}, {"task_id": 2, "project_id": 1, "status": "In Progress", "estimated_hours": 35, "required_skills": ["Python"], "assigned_member": 1}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)
        self.assertEqual(tasks[0]["assigned_member"], None)
        self.assertEqual(tasks[1]["assigned_member"], 1)

    #CT-us08-17: Valid assignment and remaining condition outcomes
    def testTaskAndMemberFoundAfterOtherEntries(self):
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