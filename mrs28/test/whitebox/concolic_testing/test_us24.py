import unittest
import z3
import builtins

from unittest.mock import patch
from source.task import Task
from mrs28.test.whitebox.concolic_testing.concolic_tracer import (ConcolicTracer, ConcolicStr)

class TestUS24Concolic(unittest.TestCase):
    def checkSubtaskName(self, operation):
        #defining the concrete and symbolic name
        tracer = ConcolicTracer()
        symbolic_length = z3.Int("name_length")
        name = ConcolicStr("AAAAA", symbolic_length, tracer)

        #recording the valid domain of string lengths
        tracer.path.append(symbolic_length >= 0)

        #supporting tymbolic string lengths
        def concolic_len(value):
            if isinstance(value, ConcolicStr):
                return value.symbolic_length()
            return builtins.len(value)

        #making a parent task that has a subtask
        tasks = [{"task_id": 1, "subtasks": [{"subtask_id": 1, "parent_task_id": 1, "name": "Existing Subtask", "description": "Testing", "status": "To Do"}]}]
        task = Task(tasks, [], [])

        #choosing the functions thats being testes
        def execute(value):
            if operation == "create_subtask":
                return task.create_subtask(1, value, "Testing")
            return task.update_subtask(1, 1, name = value)

        #running and collecting the symbolic path conditions
        with patch("source.task.len", concolic_len, create = True):
            result = execute(name)
        self.assertEqual(str(result["name"]), "AAAAA")
        print("\nFunction:", operation)
        print("Pth conditions:", tracer.path)
        self.assertEqual(len(tracer.path), 3)

        #making alternative name lengths
        for branch_index in range(1, 3):
            model = tracer.solve(branch_index)
            self.assertIsNotNone(model)
            new_length = model.eval(symbolic_length).as_long()
            new_name = "A" * new_length
            print("Generated name length:", new_length)

            #making sure that invalid names are rejected
            with self.assertRaisesRegex(ValueError, "between 3 to 100 characters"):
                execute(new_name)

    def testConcolicCreateSubtask(self):
        self.checkSubtaskName("create_subtask")

    def testConcolicUpdateSubtask(self):
        self.checkSubtaskName("update_subtask")

if __name__ == "__main__":
    unittest.main()