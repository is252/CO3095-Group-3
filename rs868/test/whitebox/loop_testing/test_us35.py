import unittest
from source.project import Project


class TestUS35(unittest.TestCase):

    def setUp(self):
        self.project = Project()

        for i in range(1, 6):
            self.project.create_project(
                f"Project {i}",
                1000,
                "2027-01-01",
                "2027-03-01",
                "Medium",
                user=f"User{i}"
            )

    def test_loop_with_no_additional_history(self):
        history = self.project.get_project_history(1)
        self.assertEqual(len(history), 1)

    def test_loop_with_one_project_history_entry(self):
        self.project.update_project(1, name="Updated Project")
        history = self.project.get_project_history(1)
        self.assertEqual(len(history), 2)

    def test_loop_with_multiple_history_entries(self):
        self.project.update_project(1, name="Updated Project")
        self.project.update_project(1, budget=2000)
        self.project.update_project(1, priority="Low")

        history = self.project.get_project_history(1)
        self.assertEqual(len(history), 4)

    def test_loop_filters_other_projects(self):
        self.project.update_project(2, name="Updated Project")

        history = self.project.get_project_history(1)

        self.assertEqual(len(history), 1)
        self.assertEqual(history[0]["project_id"], 1)

    def test_loop_returns_all_project_history(self):
        for project_id in range(1, 6):
            self.project.update_project(
                project_id,
                budget=2000
            )

        for project_id in range(1, 6):
            history = self.project.get_project_history(project_id)
            self.assertEqual(len(history), 2)


if __name__ == "__main__":
    unittest.main()