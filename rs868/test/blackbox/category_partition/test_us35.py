import unittest
from source.project import Project


class TestUS35(unittest.TestCase):

    def setUp(self):
        self.project = Project()
        self.project.create_project(
            "Software Project", 5000,
            "2027-01-01", "2027-03-01", "High",
            user="Rianna"
        )

    def test_creation_history(self):
        history = self.project.get_project_history(1)
        self.assertEqual(history[0]["action"], "Project created")

    def test_update_history(self):
        self.project.update_project(1, name="Updated Project", user="Manager")
        history = self.project.get_project_history(1)
        self.assertEqual(history[-1]["action"], "Project updated")

    def test_archive_history(self):
        self.project.archive_project(1, user="Manager")
        history = self.project.get_project_history(1)
        self.assertEqual(history[-1]["action"], "Project archived")

    def test_delete_history(self):
        self.project.archive_project(1)
        self.project.delete_project(1, user="Manager")
        history = self.project.get_project_history(1)
        self.assertEqual(history[-1]["action"], "Project deleted")

    def test_history_contains_responsible_user(self):
        history = self.project.get_project_history(1)
        self.assertEqual(history[0]["user"], "Rianna")

    def test_history_contains_date(self):
        history = self.project.get_project_history(1)
        self.assertIn("date", history[0])

    def test_history_for_different_projects(self):
        self.project.create_project(
            "Website Project", 3000,
            "2027-01-01", "2027-03-01", "Medium",
            user="Manager"
        )

        self.assertEqual(len(self.project.get_project_history(1)), 1)
        self.assertEqual(len(self.project.get_project_history(2)), 1)

    def test_history_after_multiple_updates(self):
        self.project.update_project(1, name="Updated One")
        self.project.update_project(1, budget=6000)

        history = self.project.get_project_history(1)
        self.assertEqual(len(history), 3)

    def test_history_after_bookmarking(self):
        self.project.add_bookmark(1)

        history = self.project.get_project_history(1)
        self.assertEqual(len(history), 1)

    def test_history_entries_are_independent(self):
        self.project.update_project(1, name="Updated Project")

        history = self.project.get_project_history(1)
        history[0]["action"] = "Changed locally"

        actual_history = self.project.get_project_history(1)
        self.assertEqual(actual_history[0]["action"], "Project created")


if __name__ == "__main__":
    unittest.main()