import unittest
from source.project import Project


class TestUS35(unittest.TestCase):

    def setUp(self):
        self.project = Project()
        self.project.create_project(
            "Software Project", 5000,
            "2027-01-01", "2027-03-01", "High"
        )

    def test_project_id_one(self):
        self.assertEqual(len(self.project.get_project_history(1)), 1)

    def test_project_id_zero_rejected(self):
        with self.assertRaises(ValueError):
            self.project.get_project_history(0)

    def test_negative_project_id_rejected(self):
        with self.assertRaises(ValueError):
            self.project.get_project_history(-1)

    def test_large_nonexistent_project_id(self):
        self.assertEqual(
            self.project.get_project_history(999999), []
        )

    def test_boolean_project_id_rejected(self):
        with self.assertRaises(ValueError):
            self.project.get_project_history(True)

    def test_float_project_id_rejected(self):
        with self.assertRaises(ValueError):
            self.project.get_project_history(1.5)

    def test_empty_action_rejected(self):
        with self.assertRaises(ValueError):
            self.project.record_history(1, "   ")

    def test_empty_user_rejected(self):
        with self.assertRaises(ValueError):
            self.project.record_history(1, "Project updated", "   ")

    def test_first_history_entry(self):
        history = self.project.get_project_history(1)
        self.assertEqual(history[0]["action"], "Project created")

    def test_multiple_history_entries(self):
        self.project.update_project(1, name="Updated Project")
        self.project.update_project(1, budget=6000)

        history = self.project.get_project_history(1)
        self.assertEqual(len(history), 3)


if __name__ == "__main__":
    unittest.main()