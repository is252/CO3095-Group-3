import unittest
import z3

from source.task import Task
from mrs28.test.whitebox.concolic_testing.concolic_tracer import (ConcolicTracer, ConcolicInt)

class TestUS09Concolic(unittest.TestCase):
    def testConcolicUpdateTaskStatus(self):
        #making a task with an inital stats
        tasks = [{"task_id": 1, "status": "To Do", "dependencies": [], "assigned_member": None}]

        #defining the concrete and symbolic task ID
        tracer = ConcolicTracer()
        symbolic_id = z3.Int("task_id")
        task_id = ConcolicInt(1, symbolic_id, tracer)

        #running the task status update function
        task = Task(tasks, [], [])
        result = task.update_task_status(task_id, "In Progress")
        self.assertEqual(result["status"], "In Progress")

        #showing all the collected path conditions
        print("\nInitial task ID:", int(task_id))
        print("Path conditions:", tracer.path)

        #making an alternative task ID
        model = tracer.solve(0)
        self.assertIsNotNone(model)
        new_id = model.eval(symbolic_id).as_long()
        print("Generated task ID:", new_id)

        #making sure that the invalid task ID is rejected
        with self.assertRaisesRegex(ValueError, "Invalid task ID"):
            task.update_task_status(new_id, "In Progress")

if __name__ == "__main__":
    unittest.main()