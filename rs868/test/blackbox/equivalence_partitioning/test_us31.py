import unittest
from source.project import Project


class TestUS31(unittest.TestCase):

    def setUp(self):
        self.project = Project()
        self.project.create_project(
            "Software Project", 5000,
            "2026-12-07", "2026-12-29", "High"
        )
        self.project.create_project(
            "Website Project", 3000,
            "2026-12-07", "2026-12-29", "Medium"
        )

    def test_add_valid_bookmark(self):
        self.project.add_bookmark(1)
        self.assertEqual(self.project.bookmarks, [1])

    def test_add_second_valid_bookmark(self):
        self.project.add_bookmark(1)
        self.project.add_bookmark(2)
        self.assertEqual(self.project.bookmarks, [1, 2])

    def test_duplicate_bookmark_rejected(self):
        self.project.add_bookmark(1)
        with self.assertRaises(ValueError):
            self.project.add_bookmark(1)

    def test_nonexistent_project_rejected(self):
        with self.assertRaises(ValueError):
            self.project.add_bookmark(99)

    def test_invalid_string_project_id_rejected(self):
        with self.assertRaises(ValueError):
            self.project.add_bookmark("abc")

    def test_invalid_zero_project_id_rejected(self):
        with self.assertRaises(ValueError):
            self.project.add_bookmark(0)

    def test_view_bookmarks(self):
        self.project.add_bookmark(1)
        results = self.project.get_bookmarks()
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["name"], "Software Project")

    def test_remove_bookmark(self):
        self.project.add_bookmark(1)
        self.project.remove_bookmark(1)
        self.assertEqual(self.project.bookmarks, [])


if __name__ == "__main__":
    unittest.main()