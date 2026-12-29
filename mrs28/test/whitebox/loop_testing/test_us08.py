import unittest
from unittest import result

from source.task import Task

class TestUS08(unittest.TestCase):
    #LT-us08-01: 0 iterations of L1
    def testEmptyTaskList(self):
        task =  Task(tasks = [])
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)

    #LT-us08-02: 1 iteration of L1
    def testOneTask(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = members)
        result = task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)

    #LT-us08-03:
    def testTwoTasks(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}, {"task_id": 2, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = members)
        result = task.assign_task(2, 1)
        self.assertEqual(result["assigned_member"], 1)
        self.assertEqual(tasks[0]["assigned_member"], None)

    #LT-us08-04: 5 iterations of L1
    def testMultipleTasks(self):
        tasks = []
        for i in range(1, 6):
            tasks.append({"task_id": i, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None})
        members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = members)
        result = task.assign_task(5, 1)
        self.assertEqual(result["assigned_member"], 1)
        self.assertEqual(result["task_id"], 5)

    #LT-us08-05: 0iterations of L2
    def testEmptyMemberList(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        task = Task(tasks = tasks, team_members = [])
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)

    #LT-us08-06: 1 iteration of L2
    def testOneMember(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = members)
        result = task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)

    #LT-us08-07: 2 iterations of L2
    def testTwoMembers(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}, {"member_id": 2, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = members)
        result = task.assign_task(1, 2)
        self.assertEqual(result["assigned_member"], 2)

    #LT-us08-08: 5 iterations of L2
    def testMultipleMembers(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        members = []
        for i in range(1, 6):
            members.append({"member_id": i, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40})
        task = Task(tasks = tasks, team_members = members)
        result = task.assign_task(1, 5)
        self.assertEqual(result["assigned_member"], 5)

    #LT-us08-09: 0 iterations of L3
    def testNoRequiredSkills(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": [], "assigned_member": None}]
        members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": [], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = members)
        result = task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)

    #LT-us08-10: 1 iteration of L3
    def testOneRequiredSkill(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = members)
        result = task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)

    #LT-us08-11: 2 iterations of L3
    def testTwoRequiredSkills(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python", "Git"], "assigned_member": None}]
        members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python", "Git"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = members)
        result = task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)

    #LT-us08-12: 5 iteratuons of L3
    def testMultipleRequiredSkills(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python", "Git", "SQL", "Testing", "Java"], "assigned_member": None}]
        members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python", "Git", "SQL", "Testing", "Java"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = members)
        result = task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)

    #LT-us08-13: 1 iteration L4
    def testOneTaskWorkload(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 8}]
        task = Task(tasks = tasks, team_members = members)
        result = task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)

    #LT-us08-14: 2 iterations of L4
    def testTwoWorkload(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}, {"task_id": 2, "project_id": 1, "status": "In Progress", "estimated_hours": 20, "required_skills": ["Python"], "assigned_member": 1}]
        members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 28}]
        task = Task(tasks = tasks, team_members = members)
        result = task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)

    #LT-us08-15: 5 iterations of L4
    def testMultipleTaskWorkload(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        for i in range(2, 6):
            tasks.append({"task_id": i, "project_id": 1, "status": "In Progress", "estimated_hours": 10, "required_skills": ["Python"], "assigned_member": 1})
        members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)
        self.assertEqual(tasks[0]["assigned_member"], None)

if __name__ == '__main__':
    unittest.main()