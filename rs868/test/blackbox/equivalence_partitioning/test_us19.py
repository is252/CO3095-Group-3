
import unittest
import os

from source.bug import Bug


class TestUS19EquivalencePartitioning(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_bugs.json"
        import source.bug as bug_module
        bug_module.BUG_FILE = self.test_file
        self.bug_manager = Bug()

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_valid_bug_report(self):
        bug = self.bug_manager.report_bug(
            "Login error",
            "Login page displays an error.",
            1
        )

        self.assertEqual(bug["bug_id"], 1)
        self.assertEqual(bug["project_id"], 1)

    def test_empty_title_rejected(self):
        with self.assertRaises(ValueError):
            self.bug_manager.report_bug("", "Description", 1)

    def test_empty_description_rejected(self):
        with self.assertRaises(ValueError):
            self.bug_manager.report_bug("Bug title", "", 1)

    def test_invalid_project_id_rejected(self):
        with self.assertRaises(ValueError):
            self.bug_manager.report_bug("Bug title", "Description", -1)

    def test_non_numeric_project_id_rejected(self):
        with self.assertRaises(ValueError):
            self.bug_manager.report_bug("Bug title", "Description", "abc")

    def test_bug_can_be_retrieved(self):
        self.bug_manager.report_bug("Login error", "Page crashes", 1)

        bug = self.bug_manager.get_bug(1)

        self.assertEqual(bug["title"], "Login error")

    def test_missing_bug_rejected(self):
        with self.assertRaises(ValueError):
            self.bug_manager.get_bug(99)

    def test_multiple_bugs_receive_unique_ids(self):
        first = self.bug_manager.report_bug("Bug one", "First issue", 1)
        second = self.bug_manager.report_bug("Bug two", "Second issue", 1)

        self.assertNotEqual(first["bug_id"], second["bug_id"])


if __name__ == "__main__":
    unittest.main()
