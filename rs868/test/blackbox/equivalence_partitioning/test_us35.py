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

    def test_record_valid_history(self):
        history = self.project.get_project_history(1)

        self.assertEqual(len(history), 1)
        self.assertEqual(history[0]["action"], "Project created")
        self.assertEqual(history[0]["user"], "Rianna")

    def test_history_contains_date(self):
        history = self.project.get_project_history(1)

        self.assertIn("date", history[0])
        self.assertTrue(history[0]["date"])

    def test_record_project_update(self):
        self.project.update_project(1, name="Updated Project", user="Manager")

        history = self.project.get_project_history(1)

        self.assertEqual(len(history), 2)
        self.assertEqual(history[1]["action"], "Project updated")
        self.assertEqual(history[1]["user"], "Manager")

    def test_record_project_archive(self):
        self.project.archive_project(1, user="Manager")

        history = self.project.get_project_history(1)

        self.assertEqual(history[-1]["action"], "Project archived")

    def test_record_project_deletion(self):
        self.project.archive_project(1)
        self.project.delete_project(1, user="Manager")

        history = self.project.get_project_history(1)

        self.assertEqual(history[-1]["action"], "Project deleted")
        self.assertEqual(history[-1]["user"], "Manager")

    def test_nonexistent_project_history(self):
        self.assertEqual(self.project.get_project_history(99), [])

    def test_invalid_project_id_rejected(self):
        with self.assertRaises(ValueError):
            self.project.get_project_history("abc")

    def test_history_is_returned_as_copy(self):
        history = self.project.get_project_history(1)
        history.clear()

        self.assertEqual(len(self.project.get_project_history(1)), 1)


if __name__ == "__main__":
    unittest.main()