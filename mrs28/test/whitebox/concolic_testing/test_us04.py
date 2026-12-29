import unittest
import z3

from source.project import Project
from mrs28.test.whitebox.concolic_testing.concolic_tracer import (ConcolicTracer, ConcolicInt)

class TestUS04Concolic(unittest.TestCase):
    def checkProjectID(self, operation):
        #making a project for the concrete execution
        project = Project([], [])
        project.create_project("Software Project", 5000, "07/12/2026", "29/12/2026", "High")

        #getting an archived project ready to be deleted
        if operation == "delete_project":
            project.archive_project(1)

        #defining the concrete and symbolic project ID
        tracer = ConcolicTracer()
        symbolic_id = z3.Int("project_id")
        project_id = ConcolicInt(1, symbolic_id, tracer)

        #executing the finction
        function = getattr(project, operation)
        function(project_id)
        print("\nFunction:", operation)
        print("Path conditions:", tracer.path)

        #making an alternative project ID
        model = tracer.solve(0)
        self.assertIsNotNone(model)
        new_id = model.eval(symbolic_id).as_long()
        print("Generated project ID:", new_id)

        #making sure that the invalid id isn't accepetd
        with self.assertRaisesRegex(ValueError, "Invalid project ID"):
            function(new_id)

    def testConcolicUpdateProject(self):
        self.checkProjectID("update_project")

    def testConcolicArchiveProject(self):
        self.checkProjectID("archive_project")

    def testConcolicDeleteProject(self):
        self.checkProjectID("delete_project")

if __name__ == "__main__":
    unittest.main()