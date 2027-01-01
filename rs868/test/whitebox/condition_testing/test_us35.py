import unittest
from source.project import Project


class TestUS35(unittest.TestCase):

    def setUp(self):
        self.project = Project()
        self.project.create_project(
            "Software Project", 5000,
            "2027-01-01", "2027-03-01", "High"
        )

    def test_valid_project_id(self):
        history = self.project.get_project_history(1)
        self.assertEqual(len(history), 1)

    def test_boolean_project_id_rejected(self):
        with self.assertRaises(ValueError):
            self.project.get_project_history(True)

    def test_string_project_id_rejected(self):
        with self.assertRaises(ValueError):
            self.project.get_project_history("1")

    def test_zero_project_id_rejected(self):
        with self.assertRaises(ValueError):
            self.project.get_project_history(0)

    def test_negative_project_id_rejected(self):
        with self.assertRaises(ValueError):
            self.project.get_project_history(-1)

    def test_valid_history_action(self):
        result = self.project.record_history(
            1, "Project updated", "Manager"
        )
        self.assertEqual(result["action"], "Project updated")

    def test_empty_history_action_rejected(self):
        with self.assertRaises(ValueError):
            self.project.record_history(1, "   ")

    def test_valid_responsible_user(self):
        result = self.project.record_history(
            1, "Project updated", "Manager"
        )
        self.assertEqual(result["user"], "Manager")

    def test_empty_responsible_user_rejected(self):
        with self.assertRaises(ValueError):
            self.project.record_history(1, "Project updated", "   ")


if __name__ == "__main__":
    unittest.main()
