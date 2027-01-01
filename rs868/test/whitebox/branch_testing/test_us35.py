import unittest
from source.project import Project


class TestUS35(unittest.TestCase):

    def setUp(self):
        self.project = Project()
        self.project.create_project(
            "Software Project", 5000,
            "2027-01-01", "2027-03-01", "High"
        )

    def test_valid_history_retrieval(self):
        history = self.project.get_project_history(1)
        self.assertEqual(len(history), 1)

    def test_invalid_project_id_type(self):
        with self.assertRaises(ValueError):
            self.project.get_project_history("abc")

    def test_invalid_project_id_boolean(self):
        with self.assertRaises(ValueError):
            self.project.get_project_history(True)

    def test_invalid_project_id_non_positive(self):
        with self.assertRaises(ValueError):
            self.project.get_project_history(0)

    def test_valid_history_recording(self):
        result = self.project.record_history(
            1, "Project updated", "Manager"
        )
        self.assertEqual(result["action"], "Project updated")

    def test_invalid_empty_action(self):
        with self.assertRaises(ValueError):
            self.project.record_history(1, "   ")

    def test_invalid_empty_user(self):
        with self.assertRaises(ValueError):
            self.project.record_history(
                1, "Project updated", "   "
            )

    def test_history_for_nonexistent_project(self):
        self.assertEqual(self.project.get_project_history(99), [])


if __name__ == "__main__":
    unittest.main()