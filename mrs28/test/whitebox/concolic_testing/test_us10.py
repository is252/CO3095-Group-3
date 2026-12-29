import unittest
import z3

from source.task import Task
from mrs28.test.whitebox.concolic_testing.concolic_tracer import (ConcolicTracer, ConcolicText)

class TestUS10Concolic(unittest.TestCase):
    def testConcolicSearchPriority(self):
        #defining the concrete and symbolic priority
        tracer = ConcolicTracer()
        symbolic_priority = z3.String("priority")
        priority = ConcolicText("High", symbolic_priority, tracer)

        #runnning thr task search function
        task = Task([], [], [])
        result = task.search_tasks(priority = priority)
        self.assertEqual(result, [])
        print("\nInitial priosity:", priority)
        print("Path conditions:", tracer.path)

        #cancelling out the final priority comparison
        model = tracer.solve(len(tracer.path) - 1)
        self.assertIsNotNone(model)
        new_priority = model.eval(symbolic_priority).as_string()
        print("Generated priority:", repr(new_priority))

        #making sure that an invalid priority is rejected
        with self.assertRaisesRegex(ValueError, "Invalid priority"):
            task.search_tasks(priority = new_priority)

if __name__ == "__main__":
    unittest.main()