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

    def test_bookmark_first_project(self):
        self.project.add_bookmark(1)
        self.assertEqual(self.project.bookmarks, [1])

    def test_bookmark_second_project(self):
        self.project.add_bookmark(2)
        self.assertEqual(self.project.bookmarks, [2])

    def test_bookmark_multiple_projects(self):
        self.project.add_bookmark(1)
        self.project.add_bookmark(2)
        self.assertEqual(self.project.bookmarks, [1, 2])

    def test_duplicate_bookmark_rejected(self):
        self.project.add_bookmark(1)
        with self.assertRaises(ValueError):
            self.project.add_bookmark(1)

    def test_nonexistent_project_rejected(self):
        with self.assertRaises(ValueError):
            self.project.add_bookmark(3)

    def test_view_all_bookmarks(self):
        self.project.add_bookmark(1)
        self.project.add_bookmark(2)
        results = self.project.get_bookmarks()
        self.assertEqual(len(results), 2)

    def test_remove_one_of_multiple_bookmarks(self):
        self.project.add_bookmark(1)
        self.project.add_bookmark(2)
        self.project.remove_bookmark(1)
        self.assertEqual(self.project.bookmarks, [2])

    def test_remove_all_bookmarks(self):
        self.project.add_bookmark(1)
        self.project.add_bookmark(2)
        self.project.remove_bookmark(1)
        self.project.remove_bookmark(2)
        self.assertEqual(self.project.bookmarks, [])

    def test_empty_bookmarks(self):
        self.assertEqual(self.project.get_bookmarks(), [])

    def test_removed_bookmark_not_displayed(self):
        self.project.add_bookmark(1)
        self.project.remove_bookmark(1)
        self.assertEqual(self.project.get_bookmarks(), [])


if __name__ == "__main__":
    unittest.main()