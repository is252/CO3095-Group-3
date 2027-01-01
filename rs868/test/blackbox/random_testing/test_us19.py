
import unittest
import os
import random
import string

import source.bug as bug_module
from source.bug import Bug


class TestUS19RandomTesting(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_bugs.json"
        bug_module.BUG_FILE = self.test_file
        self.bug_manager = Bug()

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_random_bug_inputs(self):

        for i in range(30):
            title = ''.join(
                random.choices(string.ascii_letters, k=random.randint(1, 20))
            )

            description = ''.join(
                random.choices(string.ascii_letters + " ", k=random.randint(1, 50))
            )

            project_id = random.randint(1, 100)

            with self.subTest(i=i):
                bug = self.bug_manager.report_bug(
                    title, description, project_id
                )

                self.assertEqual(bug["title"], title)
                self.assertEqual(bug["description"], description.strip())
                self.assertEqual(bug["project_id"], project_id)

    def test_random_invalid_project_ids(self):

        invalid_ids = [0, -1, -100, "abc", None, 1.5, True]

        for project_id in invalid_ids:
            with self.subTest(project_id=project_id):
                with self.assertRaises(ValueError):
                    self.bug_manager.report_bug(
                        "Valid title", "Valid description", project_id
                    )


if __name__ == "__main__":
    unittest.main()

