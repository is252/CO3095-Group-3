import unittest
import random
from source.project import Project


class TestUS35(unittest.TestCase):

    def setUp(self):
        self.project = Project()

        for i in range(1, 11):
            self.project.create_project(
                f"Project {i}",
                1000,
                "2027-01-01",
                "2027-03-01",
                "Medium",
                user=f"User{i}"
            )

    def test_random_project_history_retrieval(self):
        project_id = random.randint(1, 10)

        history = self.project.get_project_history(project_id)

        self.assertEqual(len(history), 1)
        self.assertEqual(history[0]["project_id"], project_id)

    def test_random_project_updates(self):
        project_id = random.randint(1, 10)

        self.project.update_project(
            project_id,
            budget=random.randint(1000, 10000),
            user="RandomManager"
        )

        history = self.project.get_project_history(project_id)

        self.assertEqual(len(history), 2)
        self.assertEqual(history[-1]["action"], "Project updated")

    def test_random_history_users(self):
        project_id = random.randint(1, 10)
        username = f"Manager{random.randint(1, 100)}"

        self.project.update_project(
            project_id,
            name=f"Updated Project {project_id}",
            user=username
        )

        history = self.project.get_project_history(project_id)

        self.assertEqual(history[-1]["user"], username)

    def test_random_invalid_project_ids(self):
        invalid_ids = [0, -1, -10, True, "abc", None, 1.5]

        for project_id in invalid_ids:
            with self.assertRaises(ValueError):
                self.project.get_project_history(project_id)

    def test_random_history_recording(self):
        project_id = random.randint(1, 10)
        action = f"Custom action {random.randint(1, 100)}"

        self.project.record_history(
            project_id, action, "RandomManager"
        )

        history = self.project.get_project_history(project_id)

        self.assertEqual(history[-1]["action"], action)

    def test_random_history_entries_are_isolated(self):
        project_id = random.randint(1, 10)

        self.project.update_project(
            project_id,
            name=f"Changed Project {project_id}"
        )

        history = self.project.get_project_history(project_id)
        self.assertEqual(len(history), 2)

        self.assertEqual(
            len(self.project.get_project_history(project_id)), 2
        )


if __name__ == "__main__":
    unittest.main()