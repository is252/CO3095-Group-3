import unittest
from source.project import Project


class TestUS31(unittest.TestCase):

    def setUp(self):
        self.project = Project()
        self.project.create_project(
            "Software Project", 5000,
            "2026-12-07", "2026-12-29", "High"
        )

    def test_project_id_one(self):
        self.project.add_bookmark(1)
        self.assertEqual(self.project.bookmarks, [1])

    def test_project_id_zero_rejected(self):
        with self.assertRaises(ValueError):
            self.project.add_bookmark(0)

    def test_negative_project_id_rejected(self):
        with self.assertRaises(ValueError):
            self.project.add_bookmark(-1)

    def test_large_nonexistent_project_id_rejected(self):
        with self.assertRaises(ValueError):
            self.project.add_bookmark(999999)

    def test_boolean_project_id_rejected(self):
        with self.assertRaises(ValueError):
            self.project.add_bookmark(True)

    def test_float_project_id_rejected(self):
        with self.assertRaises(ValueError):
            self.project.add_bookmark(1.5)

    def test_remove_first_and_only_bookmark(self):
        self.project.add_bookmark(1)
        self.project.remove_bookmark(1)
        self.assertEqual(self.project.bookmarks, [])

    def test_remove_nonexistent_bookmark_rejected(self):
        with self.assertRaises(ValueError):
            self.project.remove_bookmark(1)

    def test_duplicate_bookmark_rejected(self):
        self.project.add_bookmark(1)
        with self.assertRaises(ValueError):
            self.project.add_bookmark(1)

    def test_get_empty_bookmarks(self):
        self.assertEqual(self.project.get_bookmarks(), [])


if __name__ == "__main__":
    unittest.main()