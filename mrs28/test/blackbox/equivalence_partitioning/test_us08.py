import unittest
from source.task import Task

class TestUS08(unittest.TestCase):
    #EP-us08-01: valid task assignment
    def testValidAssignment(self):
        tasks = [{
            "task_id": 1,
            "project_id": 1,
            "name": "Develop Login",
            "status": "To Do",
            "estimated_hours": 8,
            "required_skills": ["Python"],
            "assigned_member": None,
        }]
        team_members = [{
            "member_id": 1,
            "name": "John Smith",
            "project_ids": [1],
            "available": True,
            "skills": ["Python", "Testing"],
            "available_hours": 40
        }]
        task = Task(tasks = tasks, team_members = team_members)
        result = task.assign_task(1,1)
        self.assertEqual(result["assigned_member"], 1)

    #EP-us08-02: invalid task ID type
    def testInvalidTaskIDType(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.assign_task("abc", 1)

    #EP-us08-03: boolean task ID
    def testBooleanTaskID(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.assign_task(True, 1)

    #EP-us08-04: negative task ID
    def testNegativeTaskID(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.assign_task(-1, 1)

    #EP-us08-05: a nonexistent task
    def testNonexistentTask(self):
        tasks = [{"task_id": 1}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.assign_task(99, 1)

    #EP-US08-06: an invalid member ID type
    def testInvalidMemberIDType(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.assign_task(1, "abc")

    #EP-us08-07: boolean member ID
    def testBooleanMemberID(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.assign_task(1, True)

    #EP-us08-08: negative member ID
    def testNegativeMemberID(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.assign_task(1, -1)

    #EP-US09-09: nonexistent team member
    def testNonexistentMember(self):
        tasks = [{"task_id": 1}]
        team_members = [{"member_id": 1}]
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 99)

    #EP-us08-10: an incorrect project membership
    def testIncorrectProjectMembership(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [2], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)

    #EP-us08- 11: an unavailable member
    def testUnavailableMember(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": False, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)

    #EP-us08-12: a completed task
    def testCompletedTask(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "Completed", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)

    #EP-us08-13: an in progress task
    def testInProgressTask(self):
        tasks = [{"task_id": 1,"project_id": 1, "status": "In Progress", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        result = task.assign_task(1,1)
        self.assertEqual(result["assigned_member"], 1)

    #EP-us08-14: an already assigned task
    def testAlreadyAssignedTask(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": 2}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)

    #EP-us08-15: missing required skills
    def testMissingRequiredSkills(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Java"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)

    #EP-us08-16: no required skills
    def testNoRequiredSkills(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": [], "assigned_member": None}]
        team_members = [{"member_id": 1,"project_ids": [1],"available": True,"skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        result = task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)

    #EP-us08-17: an insufficient workload capacity
    def testInsufficientCapacity(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 4}]
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)

    #EP-us08-18: an existing workload in a capacity
    def testWorkloadWithinCapacity(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None},{"task_id": 2, "project_id": 1, "status": "In Progress", "estimated_hours": 20, "required_skills": ["Python"], "assigned_member": 1}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        result = task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)

    #EP-us08-19: the existing workload is more than the capacity
    def testWorkloadExceedsCapacity(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}, {"task_id": 2, "project_id": 1, "status": "In Progress", "estimated_hours": 35, "required_skills": ["Python"], "assigned_member": 1}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)

    #EP-us08-20: exclufing the finished workload
    def testCompletedWorkloadExcluded(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}, {"task_id": 2, "project_id": 1, "status": "Completed", "estimated_hours": 35, "required_skills": ["Python"], "assigned_member": 1}]
        team_members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = team_members)
        result = task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)

if __name__ == "__main__":
    unittest.main()
