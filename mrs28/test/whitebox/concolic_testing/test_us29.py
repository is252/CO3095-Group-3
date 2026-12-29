import unittest
import z3
import builtins


from unittest.mock import patch


from source import milestone
from source.milestone import Milestone
from mrs28.test.whitebox.concolic_testing.concolic_tracer import (ConcolicTracer, ConcolicText, ConcolicStr)

class TestUS29Concolic(unittest.TestCase):
    def testConcolicCreateMilestone(self):
        #defining the concrete and symbolic inputs
        tracer = ConcolicTracer()
        symbolic_length = z3.Int("name_length")
        name = ConcolicStr("AAAAA", symbolic_length, tracer)
        tracer.path.append(symbolic_length >= 0)

        def concolic_len(value):
            if isinstance(value, ConcolicStr):
                return value.symbolic_length()
            return builtins.len(value)

        projects = [{"project_id": 1, "status": "Active", "start_date": "07/12/2026", "end_date": "29/12/2026"}]
        milestone = Milestone(projects, [])

        #running and collecting path conditions
        with patch("source.milestone.len", concolic_len, create = True):
            result = milestone.create_milestone(1, name, "Testing", "20/12/2026")
            self.assertEqual(result["name"], "AAAAA")

            print("\nInitial name:", name)
            print("Path conditions:", tracer.path)
            self.assertEqual(len(tracer.path), 3)

            #making alternative concrete inputs
            for branch_index in range(1, 3):
                model = tracer.solve(branch_index)
                self.assertIsNotNone(model)
                new_length = model.eval(symbolic_length).as_long()
                new_name = "A" * new_length
                print("Generated_name length:", new_length)
                with self.assertRaisesRegex(ValueError, "between 3 to 100 characters"):
                    milestone.create_milestone(1, new_name, "Testing", "20/12/2026")

    def testConcolicUpdateMilestoneStatus(self):
        #defining the oncrete and symbolic status
        tracer = ConcolicTracer()
        symbolic_status = z3.String("status")
        status = ConcolicText("Completed", symbolic_status, tracer)

        milestones = [{"milestone_id": 1, "status": "To Do"}]
        milestone = Milestone([], milestones)

        #running and collecting the path conditions
        result = milestone.update_milestone_status(1, status)
        self.assertEqual(str(result["status"]), "Completed")

        print("\nInintial statis:", status)
        print("Path conditions:", tracer.path)

        #cancelling out the final path condition
        model = tracer.solve(len(tracer.path) -1)
        self.assertIsNotNone(model)
        new_status = model.eval(symbolic_status).as_string()
        print("Generated status:", repr(new_status))

        #running the generated concrete input
        with self.assertRaisesRegex(ValueError, "this status isn't valid"):
            milestone.update_milestone_status(1, new_status)

if __name__ == "__main__":
    unittest.main()