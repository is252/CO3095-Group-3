import unittest
from source.task import Task

class TestUS08(unittest.TestCase):
    #ST-us08-01: checking that a task ID entered as text is rejected
    def testInvalidTaskIDType(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.assign_task("1", 1)

    #ST-us08-02: checking that a neative task ID is rejected
    def testInvalidTaskIDValue(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.assign_task(-1, 1)

    #ST-us08-03: checking that a member ID entered as text is rejected
    def testInvalidMemberIDType(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.assign_task(1, "1")

    #ST-us08-04: checking that a negative member ID is rejected
    def testInvalidMemberIDValue(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.assign_task(1, -1)

    #ST-us08-05: trying to assign a task that doesn't exist
    def testTaskNotFound(self):
        task = Task()
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)

    #ST-us08-06: trying to assign a task to a member who doesn't exist
    def testMemberNotFound(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        task = Task(tasks = tasks, team_members = [])
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)

    #ST-us08-07: vhrcking that the member belongs to the right project
    def testIncorrectProjectMembership(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        members = [{"member_id": 1, "project_ids": [2], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)

    #ST-us08-08: trung to assign a task to a member who isn't available
    def testUnavailableMember(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        members = [{"member_id": 1, "project_ids": [1], "available": False, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)

    #ST-us08-09: checking that a completed task can't be assigned to a project
    def testCompletedTask(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "Completed", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)

    #ST-us08-10: checking that an unassigned task can't be assigned again
    def testAlreadyAssignedTask(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": 2}]
        members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)
        self.assertEqual(tasks[0]["assigned_member"], 2)

    #ST-us08-11: checking thst the member has the skills needed for the task
    def testMissingRequiredSkill(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}]
        members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Java"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)

    #ST-us08-12: checkign that the new task would exceed the members workload
    def testWorkloadExceeded(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}, {"task_id": 2, "project_id": 1, "status": "In Progress", "estimated_hours": 35, "required_skills": ["Python"], "assigned_member": 1}]
        members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = members)
        with self.assertRaises(ValueError):
            task.assign_task(1, 1)
        self.assertIsNone(tasks[0]["assigned_member"])

    #ST-us08-13: assigning a task when the member has the available hours
    def testSuccessfulAssignment(self):
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "estimated_hours": 8, "required_skills": ["Python"], "assigned_member": None}, {"task_id": 2, "project_id": 1, "status": "In Progress", "estimated_hours": 20, "required_skills": ["Python"], "assigned_member": 1}]
        members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]
        task = Task(tasks = tasks, team_members = members)
        result = task.assign_task(1, 1)
        self.assertEqual(result["assigned_member"], 1)
        self.assertEqual(tasks[0]["assigned_member"], 1)

if __name__ == "__main__":
    unittest.main()