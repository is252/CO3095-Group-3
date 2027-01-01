import unittest
from source.task import Task
from gp270.test.us13_helpers import DependencyAssertions, manager


class TestUS13EP(DependencyAssertions, unittest.TestCase):
    # EP13-01: Add a valid dependency to a task without prerequisites.
    def test_ep13_01_add_first(self):
        self.change(manager(), 'add_dependency', 1, 2, [2])

    # EP13-02: Append another different prerequisite, retaining existing order.
    def test_ep13_02_add_multiple(self):
        self.change(manager({1:[2],2:[],3:[]}), 'add_dependency', 1, 3, [2, 3])

    # EP13-03: Noninteger task ID.
    def test_ep13_03_bad_task_type(self):
        self.reject(manager(), 'add_dependency', ("1", 2), 'Invalid task ID.')

    # EP13-04: Nonpositive task ID.
    def test_ep13_04_bad_task_zero(self):
        self.reject(manager(), 'add_dependency', (0, 2), 'Invalid task ID.')

    # EP13-05: Unknown task ID.
    def test_ep13_05_missing_task(self):
        self.reject(manager(), 'add_dependency', (99, 2), 'Task does not exist.')

    # EP13-06: Noninteger dependency ID.
    def test_ep13_06_bad_dependency_type(self):
        self.reject(manager(), 'add_dependency', (1, 2.0), 'Invalid task ID.')

    # EP13-07: Nonpositive dependency ID.
    def test_ep13_07_bad_dependency_zero(self):
        self.reject(manager(), 'add_dependency', (1, 0), 'Invalid task ID.')

    # EP13-08: Unknown dependency ID.
    def test_ep13_08_missing_dependency(self):
        self.reject(manager(), 'add_dependency', (1, 99), 'Task does not exist.')

    # EP13-09: Direct self-dependency is invalid.
    def test_ep13_09_self(self):
        self.reject(manager(), 'add_dependency', (1, 1), 'A task cannot depend on itself.')

    # EP13-10: Dependency is in another project.
    def test_ep13_10_cross_project(self):
        self.reject(manager(), 'add_dependency', (1, 6), 'Dependencies must belong to the same project.')

    # EP13-11: Existing dependency cannot be added twice.
    def test_ep13_11_duplicate(self):
        self.reject(manager({1:[2],2:[]}), 'add_dependency', (1, 2), 'Dependency already exists.')

    # EP13-12: Reverse an existing edge; path length one.
    def test_ep13_12_direct_cycle(self):
        self.reject(manager({1:[],2:[1]}), 'add_dependency', (1, 2), 'Circular dependency detected.')

    # EP13-13: Close a path with multiple intermediate nodes.
    def test_ep13_13_indirect_cycle(self):
        self.reject(manager({1:[],2:[3],3:[4],4:[1]}), 'add_dependency', (1, 2), 'Circular dependency detected.')

    # EP13-14: Add edge to an acyclic dependency chain.
    def test_ep13_14_acyclic_chain(self):
        self.change(manager({1:[],2:[3],3:[4],4:[]}), 'add_dependency', 1, 2, [2])

    # EP13-15: Shared prerequisite visited twice is not a cycle.
    def test_ep13_15_diamond(self):
        self.change(manager({1:[],2:[3,4],3:[5],4:[5],5:[]}), 'add_dependency', 1, 2, [2])

    # EP13-16: Remove existing sole dependency.
    def test_ep13_16_remove_only(self):
        self.change(manager({1:[2],2:[]}), 'remove_dependency', 1, 2, [])

    # EP13-17: Remove only requested ID from a longer list.
    def test_ep13_17_remove_middle(self):
        self.change(manager({1:[2,3,4],2:[],3:[],4:[]}), 'remove_dependency', 1, 3, [2, 4])

    # EP13-18: Reject unrecorded dependency without mutating list.
    def test_ep13_18_remove_missing(self):
        self.reject(manager({1:[2],2:[],3:[]}), 'remove_dependency', (1, 3), 'Dependency does not exist.')

    # EP13-19: Reject invalid removal ID.
    def test_ep13_19_remove_invalid_id(self):
        self.reject(manager({1:[2],2:[]}), 'remove_dependency', (1, True), 'Invalid dependency ID.')

    # EP13-20: Reject invalid task ID during removal.
    def test_ep13_20_remove_invalid_task(self):
        self.reject(manager(), 'remove_dependency', (False, 2), 'Invalid task ID.')

    # EP13-21: Reject removal for an unknown task.
    def test_ep13_21_remove_unknown_task(self):
        self.reject(manager(), 'remove_dependency', (99, 2), 'Task does not exist.')

    # EP13-22: Retrieve zero dependencies; result is a copy.
    def test_ep13_22_get_empty(self):
        self.view(manager(), 1, [])

    # EP13-23: Retrieve all prerequisite IDs in original order; returned list independent.
    def test_ep13_23_get_multiple(self):
        self.view(manager({1:[3,2],2:[],3:[]}), 1, [3, 2])

    # EP13-24: Reject invalid lookup ID.
    def test_ep13_24_get_invalid(self):
        self.reject(manager(), 'get_dependencies', (1.0,), 'Invalid task ID.')

    # EP13-25: Reject unknown lookup ID.
    def test_ep13_25_get_unknown(self):
        self.reject(manager(), 'get_dependencies', (99,), 'Task does not exist.')

    # EP13-26: Empty task list has no valid ID.
    def test_ep13_26_empty_collection(self):
        self.reject(manager({}), 'get_dependencies', (1,), 'Task does not exist.')

    # EP13-27: Removing an edge allows the opposite edge when no path remains.
    def test_ep13_27_remove_then_reverse(self):
        m = manager({1:[2],2:[]})
        self.change(m, 'remove_dependency', 1, 2, [])
        self.change(m, 'add_dependency', 2, 1, [1])

    # EP13-28: Integration regression: cannot attach unfinished prerequisite to an In Progress task (US09).
    def test_ep13_28_started_unfinished(self):
        m = manager(statuses={1:"In Progress"})
        self.reject(m, "add_dependency", (1, 2), "Started tasks require completed dependencies.")

    # EP13-29: Integration regression: completed task cannot acquire unfinished prerequisite (US09).
    def test_ep13_29_completed_unfinished(self):
        m = manager(statuses={1:"Completed"})
        self.reject(m, "add_dependency", (1, 2), "Started tasks require completed dependencies.")

    # EP13-30: Adding a completed prerequisite to a started task is permitted.
    def test_ep13_30_started_completed_dependency(self):
        m = manager(statuses={1:"In Progress",2:"Completed"})
        self.change(m, 'add_dependency', 1, 2, [2])

    # EP13-31: Adding a completed prerequisite to a completed task is permitted.
    def test_ep13_31_completed_completed_dependency(self):
        m = manager(statuses={1:"Completed",2:"Completed"})
        self.change(m, 'add_dependency', 1, 2, [2])

if __name__ == "__main__":
    unittest.main()
