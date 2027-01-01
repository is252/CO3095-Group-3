import unittest
from source.task import Task
from gp270.test.us13_helpers import DependencyAssertions, manager


class TestUS13LT(DependencyAssertions, unittest.TestCase):
    # LT13-01: Find task at first iteration, return same record.
    def test_lt13_01_find_first(self):
        m = manager()
        self.assertIs(m._find_task(1), m.tasks[0])

    # LT13-02: Find task at last iteration.
    def test_lt13_02_find_last(self):
        m = manager()
        self.assertIs(m._find_task(6), m.tasks[-1])

    # LT13-03: Exhaust loop when no match.
    def test_lt13_03_find_missing(self):
        self.reject(manager(), '_find_task', (99,), 'Task does not exist.')

    # LT13-04: Skip loop for empty task list.
    def test_lt13_04_find_empty(self):
        self.reject(manager({}), '_find_task', (1,), 'Task does not exist.')

    # LT13-05: Initial stack node equals target, true branch.
    def test_lt13_05_cycle_same(self):
        self.assertTrue(manager()._would_create_cycle(1, 1))

    # LT13-06: Exhaust stack without finding target.
    def test_lt13_06_cycle_no_path(self):
        self.assertFalse(manager()._would_create_cycle(1, 2))

    # LT13-07: Reach target after multiple pops.
    def test_lt13_07_cycle_deep_path(self):
        self.assertTrue(manager({1:[],2:[3],3:[4],4:[1]})._would_create_cycle(1, 2))

    # LT13-08: Visited check true on repeated node in diamond.
    def test_lt13_08_cycle_shared_node(self):
        self.assertFalse(manager({1:[],2:[3,4],3:[5],4:[5],5:[]})._would_create_cycle(1, 2))

    # LT13-09: Malformed dependency reference fails safely.
    def test_lt13_09_cycle_dangling_ref(self):
        self.reject(manager({1:[],2:[99]}), '_would_create_cycle', (1, 2), 'Task does not exist.')

    # LT13-10: One iteration, target found.
    def test_lt13_10_find_one(self):
        m = manager({1:[]})
        self.assertIs(m._find_task(1), m.tasks[0])

    # LT13-11: Second iteration matches.
    def test_lt13_11_find_two(self):
        m = manager({1:[],2:[]})
        self.assertIs(m._find_task(2), m.tasks[1])

    # LT13-12: Two stack pops then return true.
    def test_lt13_12_cycle_two(self):
        self.assertTrue(manager({1:[],2:[1]})._would_create_cycle(1,2))

    # LT13-13: Iterative search through 150 nodes.
    def test_lt13_13_cycle_long(self):
        g = {i: ([i+1] if i<150 else []) for i in range(1,151)}
        m = manager(g, projects={i:1 for i in g})
        self.assertTrue(m._would_create_cycle(150,1))
        self.assertFalse(m._would_create_cycle(1,150))

    # LT13-14: Visited prevents infinite traversal even if existing data already has a cycle.
    def test_lt13_14_old_cycle_visited(self):
        self.assertFalse(manager({1:[],2:[3],3:[2]})._would_create_cycle(1,2))

if __name__ == "__main__":
    unittest.main()
