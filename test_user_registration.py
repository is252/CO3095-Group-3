import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch

from user_registration import register_user
from user_storage import load_users


class TestUserRegistration(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)

        self.test_file = Path(self.temp_dir.name) / "users.json"

        self.patcher = patch(
            "user_storage.DATA_FILE", self.test_file
        )
        self.patcher.start()
        self.addCleanup(self.patcher.stop)

    def test_successful_registration(self):
        result = register_user(
            "TestUser", "test@example.com",
            "Password123", "Password123"
        )
        self.assertEqual(result, "Registration successful")

    def test_empty_username(self):
        result = register_user(
            "", "test@example.com",
            "Password123", "Password123"
        )
        self.assertEqual(result, "Username cannot be empty")

    def test_short_username(self):
        result = register_user(
            "Ab", "test@example.com",
            "Password123", "Password123"
        )
        self.assertEqual(
            result,
            "Username must contain at least 3 characters"
        )

    def test_invalid_email(self):
        result = register_user(
            "TestUser", "invalidemail",
            "Password123", "Password123"
        )
        self.assertEqual(result, "Invalid email address")

    def test_short_password(self):
        result = register_user(
            "TestUser", "test@example.com",
            "Pass1", "Pass1"
        )
        self.assertEqual(
            result,
            "Password must contain at least 8 characters"
        )

    def test_password_mismatch(self):
        result = register_user(
            "TestUser", "test@example.com",
            "Password123", "Password456"
        )
        self.assertEqual(result, "Passwords do not match")

    def test_duplicate_username(self):
        register_user(
            "TestUser", "test@example.com",
            "Password123", "Password123"
        )
        result = register_user(
            "TestUser", "another@example.com",
            "Password123", "Password123"
        )
        self.assertEqual(result, "Username already exists")

    def test_duplicate_email(self):
        register_user(
            "TestUser", "test@example.com",
            "Password123", "Password123"
        )
        result = register_user(
            "TestUser2", "test@example.com",
            "Password123", "Password123"
        )
        self.assertEqual(result, "Email already registered")

    def test_password_storage(self):
        register_user(
            "TestUser", "test@example.com",
            "Password123", "Password123"
        )
        users = load_users()

        self.assertEqual(len(users), 1)
        self.assertIn("salt", users[0])
        self.assertIn("password_hash", users[0])
        self.assertNotEqual(
            users[0]["password_hash"], "Password123"
        )
        self.assertNotIn("password", users[0])
    def test_invalid_username_characters(self):
        result = register_user(
            "Test@User", "test@example.com",
            "Password123", "Password123"
        )
        self.assertEqual(
            result,
            "Username must contain only letters and numbers"
        )

    def test_empty_email(self):
        result = register_user(
            "TestUser", "",
            "Password123", "Password123"
        )
        self.assertEqual(result, "Email cannot be empty")

    def test_invalid_email_domain(self):
        result = register_user(
            "TestUser", "test@example",
            "Password123", "Password123"
        )
        self.assertEqual(result, "Invalid email domain")

    def test_password_without_uppercase(self):
        result = register_user(
            "TestUser", "test@example.com",
            "password123", "password123"
        )
        self.assertEqual(
            result,
            "Password must contain an uppercase letter"
        )

    def test_password_without_lowercase(self):
        result = register_user(
            "TestUser", "test@example.com",
            "PASSWORD123", "PASSWORD123"
        )
        self.assertEqual(
            result,
            "Password must contain a lowercase letter"
        )

    def test_password_without_number(self):
        result = register_user(
            "TestUser", "test@example.com",
            "PasswordABC", "PasswordABC"
        )
        self.assertEqual(
            result,
            "Password must contain a number"
        )

    def test_multiple_unique_users(self):
        register_user(
            "TestUser", "test@example.com",
            "Password123", "Password123"
        )
        result = register_user(
            "SecondUser", "second@example.com",
            "Password456", "Password456"
        )
        self.assertEqual(result, "Registration successful")
        self.assertEqual(len(load_users()), 2)

    def test_minimum_username_length(self):
        result = register_user(
            "Abc", "test@example.com",
            "Password123", "Password123"
        )
        self.assertEqual(result, "Registration successful")

if __name__ == "__main__":
    unittest.main()