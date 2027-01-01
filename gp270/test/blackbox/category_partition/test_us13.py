import unittest
from source.task import Task
from gp270.test.us13_helpers import DependencyAssertions, manager


class TestUS13CP(DependencyAssertions, unittest.TestCase):
    # CP13-01: Add specification: Add a valid dependency to a task without prerequisites.
    def test_cp13_01_add_add_first(self):
        self.change(manager(), 'add_dependency', 1, 2, [2])

    # CP13-02: Add specification: Noninteger task ID.
    def test_cp13_02_add_bad_task_type(self):
        self.reject(manager(), 'add_dependency', ("1", 2), 'Invalid task ID.')

    # CP13-03: Add specification: Nonpositive task ID.
    def test_cp13_03_add_bad_task_zero(self):
        self.reject(manager(), 'add_dependency', (0, 2), 'Invalid task ID.')

    # CP13-04: Add specification: Unknown task ID.
    def test_cp13_04_add_missing_task(self):
        self.reject(manager(), 'add_dependency', (99, 2), 'Task does not exist.')

    # CP13-05: Add specification: Noninteger dependency ID.
    def test_cp13_05_add_bad_dependency_type(self):
        self.reject(manager(), 'add_dependency', (1, 2.0), 'Invalid task ID.')

    # CP13-06: Add specification: Nonpositive dependency ID.
    def test_cp13_06_add_bad_dependency_zero(self):
        self.reject(manager(), 'add_dependency', (1, 0), 'Invalid task ID.')

    # CP13-07: Add specification: Unknown dependency ID.
    def test_cp13_07_add_missing_dependency(self):
        self.reject(manager(), 'add_dependency', (1, 99), 'Task does not exist.')

    # CP13-08: Add specification: Direct self-dependency is invalid.
    def test_cp13_08_add_self(self):
        self.reject(manager(), 'add_dependency', (1, 1), 'A task cannot depend on itself.')

    # CP13-09: Add specification: Dependency is in another project.
    def test_cp13_09_add_cross_project(self):
        self.reject(manager(), 'add_dependency', (1, 6), 'Dependencies must belong to the same project.')

    # CP13-10: Add specification: Existing dependency cannot be added twice.
    def test_cp13_10_add_duplicate(self):
        self.reject(manager({1:[2],2:[]}), 'add_dependency', (1, 2), 'Dependency already exists.')

    # CP13-11: Add specification: Reverse an existing edge; path length one.
    def test_cp13_11_add_direct_cycle(self):
        self.reject(manager({1:[],2:[1]}), 'add_dependency', (1, 2), 'Circular dependency detected.')

    # CP13-12: Add specification: Close a path with multiple intermediate nodes.
    def test_cp13_12_add_indirect_cycle(self):
        self.reject(manager({1:[],2:[3],3:[4],4:[1]}), 'add_dependency', (1, 2), 'Circular dependency detected.')

    # CP13-13: Add specification: Add edge to an acyclic dependency chain.
    def test_cp13_13_add_acyclic_chain(self):
        self.change(manager({1:[],2:[3],3:[4],4:[]}), 'add_dependency', 1, 2, [2])

    # CP13-14: Add specification: Shared prerequisite visited twice is not a cycle.
    def test_cp13_14_add_diamond(self):
        self.change(manager({1:[],2:[3,4],3:[5],4:[5],5:[]}), 'add_dependency', 1, 2, [2])

    # CP13-15: Add specification: Integration regression: cannot attach unfinished prerequisite to an In Progress task (US09).
    def test_cp13_15_add_started_unfinished(self):
        m = manager(statuses={1:"In Progress"})
        self.reject(m, "add_dependency", (1, 2), "Started tasks require completed dependencies.")

    # CP13-16: Remove specification: Remove existing sole dependency.
    def test_cp13_16_remove_remove_only(self):
        self.change(manager({1:[2],2:[]}), 'remove_dependency', 1, 2, [])

    # CP13-17: Remove specification: Remove only requested ID from a longer list.
    def test_cp13_17_remove_remove_middle(self):
        self.change(manager({1:[2,3,4],2:[],3:[],4:[]}), 'remove_dependency', 1, 3, [2, 4])

    # CP13-18: Remove specification: Reject unrecorded dependency without mutating list.
    def test_cp13_18_remove_remove_missing(self):
        self.reject(manager({1:[2],2:[],3:[]}), 'remove_dependency', (1, 3), 'Dependency does not exist.')

    # CP13-19: Remove specification: Reject invalid removal ID.
    def test_cp13_19_remove_remove_invalid_id(self):
        self.reject(manager({1:[2],2:[]}), 'remove_dependency', (1, True), 'Invalid dependency ID.')

    # CP13-20: Remove specification: Reject invalid task ID during removal.
    def test_cp13_20_remove_remove_invalid_task(self):
        self.reject(manager(), 'remove_dependency', (False, 2), 'Invalid task ID.')

    # CP13-21: Remove specification: Reject removal for an unknown task.
    def test_cp13_21_remove_remove_unknown_task(self):
        self.reject(manager(), 'remove_dependency', (99, 2), 'Task does not exist.')

    # CP13-22: Remove specification: nonpositive task ID.
    def test_cp13_22_remove_task_zero(self):
        self.reject(manager(), 'remove_dependency', (0, 2), 'Invalid task ID.')

    # CP13-23: Remove specification: nonpositive prerequisite ID.
    def test_cp13_23_remove_id_zero(self):
        self.reject(manager(), 'remove_dependency', (1, 0), 'Invalid dependency ID.')

    # CP13-24: Get specification: Retrieve zero dependencies; result is a copy.
    def test_cp13_24_get_get_empty(self):
        self.view(manager(), 1, [])

    # CP13-25: Get specification: Retrieve all prerequisite IDs in original order; returned list independent.
    def test_cp13_25_get_get_multiple(self):
        self.view(manager({1:[3,2],2:[],3:[]}), 1, [3, 2])

    # CP13-26: Get specification: Reject invalid lookup ID.
    def test_cp13_26_get_get_invalid(self):
        self.reject(manager(), 'get_dependencies', (1.0,), 'Invalid task ID.')

    # CP13-27: Get specification: Reject unknown lookup ID.
    def test_cp13_27_get_get_unknown(self):
        self.reject(manager(), 'get_dependencies', (99,), 'Task does not exist.')

    # CP13-28: Get specification: one dependency.
    def test_cp13_28_get_single(self):
        self.view(manager({1:[2],2:[]}), 1, [2])

    # CP13-29: Get specification: nonpositive ID.
    def test_cp13_29_get_zero_id(self):
        self.reject(manager(), 'get_dependencies', (0,), 'Invalid task ID.')

if __name__ == "__main__":
    unittest.main()
