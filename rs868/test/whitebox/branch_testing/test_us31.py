import unittest
from source.project import Project


class TestUS31(unittest.TestCase):

    def setUp(self):
        self.project = Project()
        self.project.create_project(
            "Software Project", 5000,
            "2026-12-07", "2026-12-29", "High"
        )

    def test_valid_project_branch(self):
        result = self.project.add_bookmark(1)
        self.assertEqual(result["project_id"], 1)

    def test_invalid_type_branch(self):
        with self.assertRaises(ValueError):
            self.project.add_bookmark("abc")

    def test_invalid_boolean_branch(self):
        with self.assertRaises(ValueError):
            self.project.add_bookmark(True)

    def test_invalid_non_positive_branch(self):
        with self.assertRaises(ValueError):
            self.project.add_bookmark(0)

    def test_nonexistent_project_branch(self):
        with self.assertRaises(ValueError):
            self.project.add_bookmark(99)

    def test_duplicate_bookmark_branch(self):
        self.project.add_bookmark(1)
        with self.assertRaises(ValueError):
            self.project.add_bookmark(1)

    def test_remove_existing_bookmark_branch(self):
        self.project.add_bookmark(1)
        self.assertTrue(self.project.remove_bookmark(1))

    def test_remove_missing_bookmark_branch(self):
        with self.assertRaises(ValueError):
            self.project.remove_bookmark(1)


if __name__ == "__main__":
    unittest.main()