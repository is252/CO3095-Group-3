import unittest
from source.project import Project

class TestUS03(unittest.TestCase):
    #LT03-01: zero iterations
    def testZeroProjects(self):
        project = Project()
        result = project.create_project("New Project", 5000, "07/12/2026", "29/12/2026", "High")
        self.assertEqual(result["project_id"], 1)

    #LT03-02: one iteration
    def testOneProject(self):
        project = Project()
        project.projects = [{"project_id": 1, "name": "Project One"}]
        result = project.create_project("New Project", 5000, "06/12/2026", "29/12/2026", "High")
        self.assertEqual(result["project_id"], 2)

    #LT03-03: two iterations
    def testTwoProjects(self):
        project = Project()
        project.projects = [{"project_id": 1, "name": "Project One"},
                            {"project_id": 2, "name": "Project Two"}]
        result = project.create_project("New Project", 5000, "07/12/2026", "29/12/2026", "High")
        self.assertEqual(result["project_id"], 3)

    #LT03-04: five iterations
    def testMultipleProjects(self):
        project = Project()
        project.projects = [{"project_id": i, "name": f"Project {i}"} for i in range(1, 6)]
        result = project.create_project("New Project", 5000, "07/12/2026", "29/12/2026", "High")
        self.assertEqual(result["project_id"], 6)

    #LT03-05: terminating the first iteration
    def testDuplicateFirstProject(self):
        project = Project()
        project.projects = [{"project_id": i, "name": f"Project {i}"} for i in range(1, 6)]
        with self.assertRaises(ValueError):
            project.create_project("Project 1", 5000, "07/12/2026", "29/12/2026", "High")

    #LT03-06: terminating at the final iteration
    def testDuplicateLastProject(self):
        project = Project()
        project.projects = [{"project_id": i, "name": f"Project {i}"} for i in range(1, 6)]
        with self.assertRaises(ValueError):
            project.create_project("Project 5", 5000, "07/12/2026", "29/12/2026", "High")

    #LT03-07: the unordered project IDs
    def testUnorderedProjectIDs(self):
        project = Project()
        project.projects = [{"project_id": 5, "name": "Project Five"},
                            {"project_id": 2, "name": "Project two"},
                            {"project_id": 1, "name": "Project One"}]
        result = project.create_project("New Project", 5000, "07/12/2026", "29/12/2026", "High")
        self.assertEqual(result["project_id"], 6)

if __name__ == "__main":
    unittest.main()