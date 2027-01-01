import unittest
from source.project import Project


class TestUS31(unittest.TestCase):

    def setUp(self):
        self.project = Project()

        for i in range(1, 6):
            self.project.create_project(
                f"Project {i}",
                1000,
                "2026-12-07",
                "2026-12-29",
                "Medium"
            )

    def test_loop_with_no_bookmarks(self):
        self.assertEqual(self.project.get_bookmarks(), [])

    def test_loop_with_one_bookmark(self):
        self.project.add_bookmark(1)
        results = self.project.get_bookmarks()
        self.assertEqual(len(results), 1)

    def test_loop_with_multiple_bookmarks(self):
        self.project.add_bookmark(1)
        self.project.add_bookmark(2)
        self.project.add_bookmark(3)

        results = self.project.get_bookmarks()
        self.assertEqual(len(results), 3)

    def test_loop_skips_unbookmarked_projects(self):
        self.project.add_bookmark(2)
        self.project.add_bookmark(4)

        results = self.project.get_bookmarks()

        self.assertEqual(
            [project["project_id"] for project in results],
            [2, 4]
        )

    def test_loop_after_removing_bookmark(self):
        self.project.add_bookmark(1)
        self.project.add_bookmark(2)
        self.project.remove_bookmark(1)

        results = self.project.get_bookmarks()

        self.assertEqual(
            [project["project_id"] for project in results],
            [2]
        )


if __name__ == "__main__":
    unittest.main()