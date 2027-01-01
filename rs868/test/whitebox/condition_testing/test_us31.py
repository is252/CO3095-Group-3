import unittest
from source.project import Project


class TestUS31(unittest.TestCase):

    def setUp(self):
        self.project = Project()
        self.project.create_project(
            "Software Project", 5000,
            "2026-12-07", "2026-12-29", "High"
        )

    def test_valid_integer_project_id(self):
        self.project.add_bookmark(1)
        self.assertEqual(self.project.bookmarks, [1])

    def test_boolean_project_id_rejected(self):
        with self.assertRaises(ValueError):
            self.project.add_bookmark(True)

    def test_non_integer_project_id_rejected(self):
        with self.assertRaises(ValueError):
            self.project.add_bookmark("1")

    def test_positive_nonexistent_project_id_rejected(self):
        with self.assertRaises(ValueError):
            self.project.add_bookmark(2)

    def test_duplicate_bookmark_condition(self):
        self.project.add_bookmark(1)
        with self.assertRaises(ValueError):
            self.project.add_bookmark(1)

    def test_remove_bookmark_condition(self):
        self.project.add_bookmark(1)
        self.assertTrue(self.project.remove_bookmark(1))

    def test_remove_unbookmarked_project_rejected(self):
        with self.assertRaises(ValueError):
            self.project.remove_bookmark(1)


if __name__ == "__main__":
    unittest.main()