import unittest
import z3

from datetime import date, timedelta

from coverage import tracer

from source.task import Task
from mrs28.test.whitebox.concolic_testing.concolic_tracer import (ConcolicTracer, ConcolicText)

class TestUS12Concolic(unittest.TestCase):
    def testConcolicOverdueTasks(self):
        #defining the concreet and symbolic tasks status
        tracer = ConcolicTracer()
        symbolic_status = z3.String("status")
        status = ConcolicText("To Do", symbolic_status, tracer)

        #making a deadline thats set in the past
        deadline = (date.today() - timedelta(days = 1))
        deadline = deadline.strftime("%d/%m/%Y")
        tasks = [{"task_id": 1, "deadline": deadline, "status": status}]

        #running the overdue task detection function
        task = Task(tasks, [], [])
        result = task.detect_overdue_tasks()
        self.assertEqual(len(result), 1)
        print("\nInitial status:", status)
        print("Path conditions:", tracer.path)

        #making an alternatove task status
        model = tracer.solve(0)
        self.assertIsNotNone(model)
        new_status = model.eval(symbolic_status).as_string()
        print("Generated status:", new_status)

        #running the alternative path
        tasks[0]["status"] = new_status
        result = task.detect_overdue_tasks()

        #the finished tasks that should't be overdue
        self.assertEqual(new_status, "Completed")
        self.assertEqual(result, [])

if __name__ == "__main__":
    unittest.main()