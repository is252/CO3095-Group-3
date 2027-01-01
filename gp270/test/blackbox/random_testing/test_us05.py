"""US05 random testing: fixed seed, 100 accepted and 100 rejected generated inputs."""
import random
import string
import unittest

from gp270.test.us05_helpers import RegistrationAssertions, account, make_manager


class TestUS05Random(RegistrationAssertions, unittest.TestCase):
    def test_rt05_01_random_valid(self):
        # RT05-01: sample independently from valid partitions.
        rng = random.Random(27005)
        for index in range(100):
            name = "".join(rng.choices(string.ascii_letters, k=rng.randint(3, 20)))
            role = "".join(rng.choices(string.ascii_letters, k=rng.randint(1, 12)))
            skills = rng.sample(["Python", "Git", "SQL", "Go", "Testing"], rng.randint(0, 5))
            hours = rng.choice([0, rng.randint(1, 100), rng.uniform(0.01, 100)])
            with self.subTest(index=index, name=name, hours=hours):
                manager = make_manager(users=[account(name)])
                self.assert_registered(manager, username=name, role=role,
                                       skills=skills, hours=hours)

    def test_rt05_02_random_invalid(self):
        # RT05-02: inject one invalid partition at a time (20 samples each).
        rng = random.Random(27006)
        for index in range(100):
            choice = index % 5
            kwargs = {}
            if choice == 0:
                kwargs["username"] = rng.choice(["Unknown", "Nobody", "Missing123"])
                error = "User account does not exist."
            elif choice == 1:
                kwargs["role"] = " " * rng.randint(0, 20)
                error = "Role must be non-empty text."
            elif choice == 2:
                kwargs["skills"] = ["Python", " " * rng.randint(0, 20)]
                error = "Invalid skill."
            elif choice == 3:
                kwargs["hours"] = -rng.uniform(0.01, 100)
                error = "Available hours cannot be negative."
            else:
                kwargs["hours"] = str(rng.randint(0, 100))
                error = "Available hours must be numeric."
            with self.subTest(index=index, partition=choice, values=kwargs):
                self.assert_rejected(make_manager(), error, **kwargs)


if __name__ == "__main__":
    unittest.main()
