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

    def test_record_history_statements(self):
        history = self.project.get_project_history(1)

        self.assertEqual(len(history), 1)
        self.assertEqual(history[0]["project_id"], 1)
        self.assertEqual(history[0]["action"], "Project created")
        self.assertEqual(history[0]["user"], "Rianna")

    def test_update_history_statements(self):
        self.project.update_project(1, name="Updated Project")

        history = self.project.get_project_history(1)

        self.assertEqual(len(history), 2)
        self.assertEqual(history[-1]["action"], "Project updated")

    def test_archive_history_statements(self):
        self.project.archive_project(1)

        history = self.project.get_project_history(1)

        self.assertEqual(history[-1]["action"], "Project archived")

    def test_delete_history_statements(self):
        self.project.archive_project(1)
        self.project.delete_project(1)

        history = self.project.get_project_history(1)

        self.assertEqual(history[-1]["action"], "Project deleted")

    def test_empty_history_result(self):
        self.assertEqual(self.project.get_project_history(99), [])


if __name__ == "__main__":
    unittest.main()