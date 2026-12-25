
from z3 import Int, Solver, sat


def analyse_path(description, variable, constraints):
    solver = Solver()
    solver.add(*constraints)

    print(f"\nPath: {description}")
    print(f"Constraints: {constraints}")

    if solver.check() == sat:
        model = solver.model()
        print("Result: SAT")
        print(f"Generated value: {model[variable]}")
    else:
        print("Result: UNSAT")


username_length = Int("username_length")
password_length = Int("password_length")


analyse_path(
    "Empty username",
    username_length,
    [username_length == 0]
)

analyse_path(
    "Username too short",
    username_length,
    [username_length > 0, username_length < 3]
)

analyse_path(
    "Valid username length",
    username_length,
    [username_length >= 3]
)

analyse_path(
    "Password too short",
    password_length,
    [password_length >= 0, password_length < 8]
)

analyse_path(
    "Valid password length",
    password_length,
    [password_length >= 8]
)

analyse_path(
    "Impossible username length",
    username_length,
    [username_length < 3, username_length >= 3]
)
