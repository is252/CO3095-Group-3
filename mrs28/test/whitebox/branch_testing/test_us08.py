import unittest
from source.task import Task

class TestUS08(unittest.TestCase):
    #BT-us08-01:checking both validation rules for th etask ID
    def testInvalidTaskID(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.assign_task("1", 1)
        with self.assertRaises(ValueError):
            task.assign_task(-1, 1)

    #BT-us08-02: checking both validation rules for the mmeber ID
    def testInvalidMemberID(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.assign_task(1, "1")
        with self.assertRaises(ValueError):
            task.assign_task(1, -1)

    #BT-us08-03: searching the task list without finding a matching ID
    def testTaskNotFound(self):
        tasks = [{"task_id": 2, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        task = Task(tasks = tasks)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)

    #BT-us09-04: searching the member list without finding a matching ID
    def testMemerNotFound(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        members = [{"member_id": 2, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)

    #BT-us09-05: trying to assign a task to someone whos on another project
    def testIncorrectProjectMembership(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        members = [{"member_id": 1, "project_ids": [2], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)

    #BT-us09-06: checking what happens when a member is unavailable
    def testUnavailableMember(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        members = [{"member_id": 1, "project_ids": [1], "available": False, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)

    #BT-us09-07: checking that a completed task can't be assigned
    def testCompletedTask(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "Completed", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)

    #BT-us09-08: truing to assign a task that already has a member
    def testAlreadyAssignedTask(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": 2}]
        members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)
        self.assertEqual(tasks[0]["assigned_member"], 2)

    #BT-us09-09: checking that assignment fails when a requires skill is missing
    def testMissingRequiredSkill(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python", "Git"], "assigned_member": None}]
        members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)

    #BT-us09-10: checking that the skills loop is skipped when no skills are needed
    def testNoRequiredSkills(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": [], "assigned_member": None}]
        members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": [], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = members)
        result = task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)

    #BT-us09-11: checking that the assignment fails when the workload is over the capacity
    def testWorkloadExceeded(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}, {"task_id": 2, "project_id": 1, "status": "In Progress", "estimated_hours": 35, "required_skills": ["Python"], "assigned_member": 1}]
        members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)
        self.assertEqual(tasks[0]["assigned_member"], None)

    #BT-us09-12: including an unfinished task in the members workload
    def testUnfinishedTaskWorkload(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}, {"task_id": 2, "project_id": 1, "status": "In Progress", "estimated_hours": 20, "required_skills": ["Python"], "assigned_member": 1}]
        members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = members)
        result = task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)

    #BT-us09-13: checking that completed tasks aren't inclided in the worklaod
    def testCompletedTaskWorkload(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}, {"task_id": 2, "project_id": 1, "status": "Completed", "estimated_hours": 35, "required_skills": ["Python"], "assigned_member": 1}]
        members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = members)
        result = task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)

    #BT-us09-14: finding the right task and member after checking other entries
    def testFindTaskAndMember(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}, {"task_id": 2, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}, {"member_id": 2, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = members)
        result = task.assign_task(2, 2)
        self.assertEqual(result["task_id"], 2)
        self.assertEqual(result["assigned_member"], 2)
        self.assertIsNone(tasks[0]["assigned_member"])

    #BT-us09-15: assigning a task when all the requirements are met
    def testSuccessfulAssignment(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = members)
        result = task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)
        self.assertEqual(tasks[0]["assigned_member"], 1)

if __name__ == "__main__":
    unittest.main()