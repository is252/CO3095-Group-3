import unittest
from source.task import Task
from gp270.test.us13_helpers import DependencyAssertions, manager


class TestUS13BVA(DependencyAssertions, unittest.TestCase):
    # BVA13-01: add_dependency: ID -1, boundary below positive or just outside fixture.
    def test_bva13_01_add_dependency_minus1(self):
        self.reject(manager(), 'add_dependency', (-1, 2), 'Invalid task ID.')

    # BVA13-02: add_dependency: ID 0, boundary below positive or just outside fixture.
    def test_bva13_02_add_dependency_0(self):
        self.reject(manager(), 'add_dependency', (0, 2), 'Invalid task ID.')

    # BVA13-03: add_dependency: ID 7, boundary below positive or just outside fixture.
    def test_bva13_03_add_dependency_7(self):
        self.reject(manager(), 'add_dependency', (7, 2), 'Task does not exist.')

    # BVA13-04: remove_dependency: ID -1, boundary below positive or just outside fixture.
    def test_bva13_04_remove_dependency_minus1(self):
        self.reject(manager(), 'remove_dependency', (-1, 2), 'Invalid task ID.')

    # BVA13-05: remove_dependency: ID 0, boundary below positive or just outside fixture.
    def test_bva13_05_remove_dependency_0(self):
        self.reject(manager(), 'remove_dependency', (0, 2), 'Invalid task ID.')

    # BVA13-06: remove_dependency: ID 7, boundary below positive or just outside fixture.
    def test_bva13_06_remove_dependency_7(self):
        self.reject(manager(), 'remove_dependency', (7, 2), 'Task does not exist.')

    # BVA13-07: get_dependencies: ID -1, boundary below positive or just outside fixture.
    def test_bva13_07_get_dependencies_minus1(self):
        self.reject(manager(), 'get_dependencies', (-1,), 'Invalid task ID.')

    # BVA13-08: get_dependencies: ID 0, boundary below positive or just outside fixture.
    def test_bva13_08_get_dependencies_0(self):
        self.reject(manager(), 'get_dependencies', (0,), 'Invalid task ID.')

    # BVA13-09: get_dependencies: ID 7, boundary below positive or just outside fixture.
    def test_bva13_09_get_dependencies_7(self):
        self.reject(manager(), 'get_dependencies', (7,), 'Task does not exist.')

    # BVA13-10: Smallest positive existing task ID.
    def test_bva13_10_id_one(self):
        self.change(manager(), 'add_dependency', 1, 2, [2])

    # BVA13-11: Next positive ID.
    def test_bva13_11_id_two(self):
        self.change(manager(), 'add_dependency', 2, 1, [1])

    # BVA13-12: Highest existing fixture ID.
    def test_bva13_12_id_six(self):
        self.view(manager(), 6, [])

    # BVA13-13: Dependency ID immediately below minimum.
    def test_bva13_13_dependency_zero(self):
        self.reject(manager(), 'add_dependency', (1, 0), 'Invalid task ID.')

    # BVA13-14: Dependency ID at minimum.
    def test_bva13_14_dependency_one(self):
        self.change(manager(), 'add_dependency', 2, 1, [1])

    # BVA13-15: Dependency ID immediately above minimum.
    def test_bva13_15_dependency_two(self):
        self.change(manager(), 'add_dependency', 1, 2, [2])

    # BVA13-16: ID immediately beyond fixture.
    def test_bva13_16_dependency_above_max_fixture(self):
        self.reject(manager(), 'add_dependency', (1, 7), 'Task does not exist.')

    # BVA13-17: Removal ID -1.
    def test_bva13_17_remove_dependency_negative(self):
        self.reject(manager(), 'remove_dependency', (1, -1), 'Invalid dependency ID.')

    # BVA13-18: Removal ID 0.
    def test_bva13_18_remove_dependency_zero(self):
        self.reject(manager(), 'remove_dependency', (1, 0), 'Invalid dependency ID.')

    # BVA13-19: Remove one valid dependency with ID 1.
    def test_bva13_19_remove_dependency_one(self):
        self.change(manager({1:[],2:[1]}), 'remove_dependency', 2, 1, [])

    # BVA13-20: Remove valid ID 2.
    def test_bva13_20_remove_dependency_two(self):
        self.change(manager({1:[2],2:[]}), 'remove_dependency', 1, 2, [])

    # BVA13-21: Number of dependencies increases 0 to 1.
    def test_bva13_21_empty_to_one(self):
        self.change(manager(), 'add_dependency', 1, 2, [2])

    # BVA13-22: Number increases 1 to 2.
    def test_bva13_22_one_to_two(self):
        self.change(manager({1:[2],2:[],3:[]}), 'add_dependency', 1, 3, [2,3])

    # BVA13-23: Number decreases 1 to 0.
    def test_bva13_23_one_to_zero(self):
        self.change(manager({1:[2],2:[]}), 'remove_dependency', 1, 2, [])

    # BVA13-24: Number decreases 2 to 1.
    def test_bva13_24_two_to_one(self):
        self.change(manager({1:[2,3],2:[],3:[]}), 'remove_dependency', 1, 2, [3])

if __name__ == "__main__":
    unittest.main()
