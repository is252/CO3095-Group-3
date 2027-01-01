import unittest
import random
from source.project import Project


class TestUS31(unittest.TestCase):

    def setUp(self):
        self.project = Project()

        for i in range(1, 11):
            self.project.create_project(
                f"Project {i}",
                1000,
                "2026-12-07",
                "2026-12-29",
                "Medium"
            )

    def test_random_valid_bookmarks(self):
        project_ids = random.sample(range(1, 11), 5)

        for project_id in project_ids:
            self.project.add_bookmark(project_id)

        self.assertEqual(len(self.project.get_bookmarks()), 5)

    def test_random_bookmark_removal(self):
        project_ids = random.sample(range(1, 11), 5)

        for project_id in project_ids:
            self.project.add_bookmark(project_id)

        removed_id = random.choice(project_ids)
        self.project.remove_bookmark(removed_id)

        self.assertEqual(len(self.project.get_bookmarks()), 4)
        self.assertNotIn(removed_id, self.project.bookmarks)

    def test_random_duplicate_bookmarks(self):
        project_id = random.randint(1, 10)
        self.project.add_bookmark(project_id)

        with self.assertRaises(ValueError):
            self.project.add_bookmark(project_id)

    def test_random_invalid_project_ids(self):
        invalid_ids = [0, -1, 999, "abc", None, True, 1.5]

        for project_id in invalid_ids:
            with self.assertRaises(ValueError):
                self.project.add_bookmark(project_id)

    def test_random_bookmark_view(self):
        project_ids = random.sample(range(1, 11), 3)

        for project_id in project_ids:
            self.project.add_bookmark(project_id)

        results = self.project.get_bookmarks()

        self.assertEqual(len(results), 3)
        self.assertEqual(
            {project["project_id"] for project in results},
            set(project_ids)
        )

    def test_random_remove_all_bookmarks(self):
        project_ids = random.sample(range(1, 11), 5)

        for project_id in project_ids:
            self.project.add_bookmark(project_id)

        for project_id in project_ids:
            self.project.remove_bookmark(project_id)

        self.assertEqual(self.project.get_bookmarks(), [])


if __name__ == "__main__":
    unittest.main()