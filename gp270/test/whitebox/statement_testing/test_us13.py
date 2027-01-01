import unittest
from source.task import Task
from gp270.test.us13_helpers import DependencyAssertions, manager


class TestUS13ST(DependencyAssertions, unittest.TestCase):
    # ST13-01: Find task at first iteration, return same record.
    def test_st13_01_find_first(self):
        m = manager()
        self.assertIs(m._find_task(1), m.tasks[0])

    # ST13-02: Find task at last iteration.
    def test_st13_02_find_last(self):
        m = manager()
        self.assertIs(m._find_task(6), m.tasks[-1])

    # ST13-03: Exhaust loop when no match.
    def test_st13_03_find_missing(self):
        self.reject(manager(), '_find_task', (99,), 'Task does not exist.')

    # ST13-04: Skip loop for empty task list.
    def test_st13_04_find_empty(self):
        self.reject(manager({}), '_find_task', (1,), 'Task does not exist.')

    # ST13-05: Type guard true, short-circuit second operand.
    def test_st13_05_find_wrong_type(self):
        self.reject(manager(), '_find_task', (True,), 'Invalid task ID.')

    # ST13-06: Type guard false and <=0 true.
    def test_st13_06_find_nonpositive(self):
        self.reject(manager(), '_find_task', (0,), 'Invalid task ID.')

    # ST13-07: Initial stack node equals target, true branch.
    def test_st13_07_cycle_same(self):
        self.assertTrue(manager()._would_create_cycle(1, 1))

    # ST13-08: Exhaust stack without finding target.
    def test_st13_08_cycle_no_path(self):
        self.assertFalse(manager()._would_create_cycle(1, 2))

    # ST13-09: Reach target after multiple pops.
    def test_st13_09_cycle_deep_path(self):
        self.assertTrue(manager({1:[],2:[3],3:[4],4:[1]})._would_create_cycle(1, 2))

    # ST13-10: Visited check true on repeated node in diamond.
    def test_st13_10_cycle_shared_node(self):
        self.assertFalse(manager({1:[],2:[3,4],3:[5],4:[5],5:[]})._would_create_cycle(1, 2))

    # ST13-11: Malformed dependency reference fails safely.
    def test_st13_11_cycle_dangling_ref(self):
        self.reject(manager({1:[],2:[99]}), '_would_create_cycle', (1, 2), 'Task does not exist.')

    # ST13-12: Add a valid dependency to a task without prerequisites.
    def test_st13_12_add_first(self):
        self.change(manager(), 'add_dependency', 1, 2, [2])

    # ST13-13: Direct self-dependency is invalid.
    def test_st13_13_self(self):
        self.reject(manager(), 'add_dependency', (1, 1), 'A task cannot depend on itself.')

    # ST13-14: Dependency is in another project.
    def test_st13_14_cross_project(self):
        self.reject(manager(), 'add_dependency', (1, 6), 'Dependencies must belong to the same project.')

    # ST13-15: Existing dependency cannot be added twice.
    def test_st13_15_duplicate(self):
        self.reject(manager({1:[2],2:[]}), 'add_dependency', (1, 2), 'Dependency already exists.')

    # ST13-16: Close a path with multiple intermediate nodes.
    def test_st13_16_indirect_cycle(self):
        self.reject(manager({1:[],2:[3],3:[4],4:[1]}), 'add_dependency', (1, 2), 'Circular dependency detected.')

    # ST13-17: Remove existing sole dependency.
    def test_st13_17_remove_only(self):
        self.change(manager({1:[2],2:[]}), 'remove_dependency', 1, 2, [])

    # ST13-18: Reject unrecorded dependency without mutating list.
    def test_st13_18_remove_missing(self):
        self.reject(manager({1:[2],2:[],3:[]}), 'remove_dependency', (1, 3), 'Dependency does not exist.')

    # ST13-19: Reject invalid removal ID.
    def test_st13_19_remove_invalid_id(self):
        self.reject(manager({1:[2],2:[]}), 'remove_dependency', (1, True), 'Invalid dependency ID.')

    # ST13-20: Retrieve zero dependencies; result is a copy.
    def test_st13_20_get_empty(self):
        self.view(manager(), 1, [])

    # ST13-21: Integration regression: cannot attach unfinished prerequisite to an In Progress task (US09).
    def test_st13_21_started_unfinished(self):
        m = manager(statuses={1:"In Progress"})
        self.reject(m, "add_dependency", (1, 2), "Started tasks require completed dependencies.")

    # ST13-22: Adding a completed prerequisite to a started task is permitted.
    def test_st13_22_started_completed_dependency(self):
        m = manager(statuses={1:"In Progress",2:"Completed"})
        self.change(m, 'add_dependency', 1, 2, [2])

if __name__ == "__main__":
    unittest.main()
