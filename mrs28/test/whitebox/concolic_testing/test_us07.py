import unittest
import z3

from source.task import Task
from mrs28.test.whitebox.concolic_testing.concolic_tracer import (ConcolicTracer, ConcolicInt)

class TestUS07Concolic(unittest.TestCase):
    def testConcolicEstimatedHours(self):
        #making the project to make the tasks
        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]

        #defining the concreate and symbolic estimated hours
        tracer = ConcolicTracer()
        symbolic_hours = z3.Int("estimated_hours")
        hours = ConcolicInt(10, symbolic_hours, tracer)

        #doing the task creation function
        task = Task([], [], projects)
        result = task.create_task(1, "Software Task", "Testing software", "High", "20/12/2026", hours, [], [])
        self.assertEqual(result["estimated_hours"], 10)

        #showing the collected symbolic path conditions
        print("\nInitial estimated hours:", int(hours))
        print("Path conditions:", tracer.path)
        self.assertEqual(len(tracer.path), 2)

        #looking through alternative paths
        for branch_index in range(len(tracer.path)):
            model = tracer.solve(branch_index)
            self.assertIsNotNone(model)
            new_hours = model.eval(symbolic_hours).as_long()
            print("Generated estimated hours:", new_hours)
            #making a new task object
            new_task = Task([], [], projects)

            #making sure that the invalid estimated hours are rejected
            with self.assertRaisesRegex(ValueError, "Estimated hours"):
                new_task.create_task(1, "Software Task", "Testing software", "High", "20/12/2026", new_hours, [], [])

if __name__ == "__main__":
    unittest.main()