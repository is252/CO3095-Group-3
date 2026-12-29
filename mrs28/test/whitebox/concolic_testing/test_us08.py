import unittest
import z3

from source.task import Task
from mrs28.test.whitebox.concolic_testing.concolic_tracer import (ConcolicTracer, ConcolicInt)

class TestUS08Concolic(unittest.TestCase):
    def testConcolicAssignTask(self):
        #making a task for the assignment
        tasks = [{"task_id": 1, "project_id": 1, "status": "To Do", "assigned_member": None, "required_skills": ["Python"], "estimated_hours": 10}]
        #making an available team member
        members = [{"member_id": 1, "project_ids": [1], "available": True, "skills": ["Python"], "available_hours": 40}]

        #defining the concrete and symbolic task ID
        tracer = ConcolicTracer()
        symbolic_id = z3.Int("task_id")
        task_id = ConcolicInt(1, symbolic_id, tracer)

        #running the task assignment function
        task = Task(tasks, members, [])
        result = task.assign_task(task_id, 1)
        self.assertEqual(result["assigned_member"], 1)

        #shwing all the path conditions
        print("\nInitial task ID:", int(task_id))
        print("Path conditions:", tracer.path)

        #making an alternative task ID
        model = tracer.solve(0)
        self.assertIsNotNone(model)
        new_id = model.eval(symbolic_id).as_long()
        print("Generated task ID:", new_id)

        #making sure that the invalid task ID is rejected
        with self.assertRaisesRegex(ValueError, "Invalid task ID"):
            task.assign_task(new_id, 1)

if __name__ == "__main__":
    unittest.main()