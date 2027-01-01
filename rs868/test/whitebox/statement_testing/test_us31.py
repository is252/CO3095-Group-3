import unittest
from source.project import Project


class TestUS31(unittest.TestCase):

    def setUp(self):
        self.project = Project()
        self.project.create_project(
            "Software Project", 5000,
            "2026-12-07", "2026-12-29", "High"
        )

    def test_add_bookmark_statements(self):
        result = self.project.add_bookmark(1)
        self.assertEqual(result["project_id"], 1)
        self.assertEqual(self.project.bookmarks, [1])

    def test_get_bookmarks_statements(self):
        self.project.add_bookmark(1)
        result = self.project.get_bookmarks()
        self.assertEqual(len(result), 1)

    def test_remove_bookmark_statements(self):
        self.project.add_bookmark(1)
        result = self.project.remove_bookmark(1)
        self.assertTrue(result)
        self.assertEqual(self.project.bookmarks, [])

    def test_invalid_bookmark_statements(self):
        with self.assertRaises(ValueError):
            self.project.add_bookmark(99)

    def test_duplicate_bookmark_statements(self):
        self.project.add_bookmark(1)
        with self.assertRaises(ValueError):
            self.project.add_bookmark(1)


if __name__ == "__main__":
    unittest.main()