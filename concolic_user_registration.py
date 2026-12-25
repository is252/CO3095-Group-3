
from z3 import Int, Solver, Not, sat
from tempfile import TemporaryDirectory
from pathlib import Path
from unittest.mock import patch
from user_registration import register_user


def execute_registration(username, password, expected):
    result = register_user(
        username,
        "concolic@example.com",
        password,
        password
    )

    print(f"Username: {username!r}")
    print(f"Username length: {len(username)}")
    print(f"Password length: {len(password)}")
    print(f"Expected: {expected}")
    print(f"Actual: {result}")

    assert result == expected, "Test failed"
    print("Test result: PASS\n")


def run_concolic_tests():
    with TemporaryDirectory() as directory:
        test_file = Path(directory) / "users.json"

        with patch("user_storage.DATA_FILE", test_file):

            # Test 1: Concrete username execution
            print("TEST 1: Concrete username execution")

            execute_registration(
                "Ab",
                "Password1",
                "Username must contain at least 3 characters"
            )

            # Test 2: Alternative username path
            username_length = Int("username_length")
            path_condition = username_length < 3

            solver = Solver()
            solver.add(Not(path_condition))
            solver.add(username_length == 3)

            print("TEST 2: Alternative username path")
            print("Negated condition: username_length >= 3")

            assert solver.check() == sat
            length = solver.model()[username_length].as_long()
            generated_username = "A" * length

            execute_registration(
                generated_username,
                "Password1",
                "Registration successful"
            )

            test_file.unlink(missing_ok=True)

            # Test 3: Concrete password execution
            print("TEST 3: Concrete password execution")

            execute_registration(
                "UserTwo",
                "Pass1",
                "Password must contain at least 8 characters"
            )

            # Test 4: Alternative password path
            password_length = Int("password_length")
            path_condition = password_length < 8

            solver = Solver()
            solver.add(Not(path_condition))
            solver.add(password_length == 8)

            print("TEST 4: Alternative password path")
            print("Negated condition: password_length >= 8")

            assert solver.check() == sat
            length = solver.model()[password_length].as_long()
            generated_password = "Aa1" + "a" * (length - 3)

            execute_registration(
                "UserTwo",
                generated_password,
                "Registration successful"
            )

    print("All 4 concolic tests passed.")


if __name__ == "__main__":
    run_concolic_tests()
