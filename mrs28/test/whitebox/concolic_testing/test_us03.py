import unittest
import z3

from source.project import Project
from mrs28.test.whitebox.concolic_testing.concolic_tracer import (ConcolicTracer, ConcolicInt, ConcolicStr)
from unittest.mock import patch
import builtins

class testUS03Concolic(unittest.TestCase):
    def testConcolicBudget(self):
        #making the oncolic tarcer
        tracer = ConcolicTracer()
        symbolic_budget = z3.Int("budget")
        budget = ConcolicInt(5000, symbolic_budget, tracer)

        #making a new project
        project = Project()

        #executing the create_project function
        result = project.create_project("Software Project", budget, "07/12/2026", "29/12/2026", "High")

        #making sure the project was made
        self.assertEqual(result["budget"], 5000)
        print("\nInitial budget:", int(budget))
        print("Path conditions:", tracer.path)

        #making sure that both the budget comparisons were recorded
        self.assertEqual(len(tracer.path), 2)

        #going through other possible execution paths
        for branch_index in range(len(tracer.path)):
            model = tracer.solve(branch_index)
            self.assertIsNotNone(model)
            new_budget = model.eval(symbolic_budget).as_long()
            print("Generated budget:", new_budget)
            new_project = Project([], [])
            with self.assertRaisesRegex(ValueError, "Budget has to be between 0 and 1000000"):
                new_project.create_project("Software Project", new_budget, "07/12/2026", "29/12/2026", "High")

    def testConcolicNameLength(self):
        #making the concolic tracer
        tracer = ConcolicTracer()
        symbolic_length = z3.Int("name_length")
        name = ConcolicStr("AAAAA", symbolic_length, tracer)

        #handling symbolic string lengths during the execution
        def concolic_len(value):
            if isinstance(value, ConcolicStr):
                return value.symbolic_length()
            return builtins.len(value)
        tracer.path.append(symbolic_length >= 0)
        #making a new project
        project = Project([], [])

        #restricting the name to repeated letter to get away from whitesapce and character validation
        name = ConcolicStr("AAAAA", symbolic_length, tracer)
        with patch("source.project.len", concolic_len, create = True):
            result = project.create_project(name, 5000, "07/12/2026", "29/12/2026", "High")
        #making sure the project was made
        self.assertEqual(result["name"], "AAAAA")

        #showing the path consitions
        print("\nInitial name:", name)
        print("Path conditions:", tracer.path)
        self.assertEqual(len(tracer.path), 3)
        for branch_index in range(1, 3):
            model = tracer.solve(branch_index)
            self.assertIsNotNone(model)
            new_length = model.eval(symbolic_length).as_long()
            new_name = "A" * new_length
            print("Generated name:", repr(new_name))
            print("Generated name length:", new_length)
            new_project = Project([], [])
            with self.assertRaisesRegex(ValueError, "Project name has to be between 3 to 100 characters"):
                new_project.create_project(new_name, 5000, "07/12/2026", "29/12/2026", "High")

if __name__ == "__main__":
    unittest.main()