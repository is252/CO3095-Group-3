import unittest
from source.task import Task
from gp270.test.us13_helpers import DependencyAssertions, manager


class TestUS13CT(DependencyAssertions, unittest.TestCase):
    # CT13-01: Find task at first iteration, return same record.
    def test_ct13_01_find_first(self):
        m = manager()
        self.assertIs(m._find_task(1), m.tasks[0])

    # CT13-02: Find task at last iteration.
    def test_ct13_02_find_last(self):
        m = manager()
        self.assertIs(m._find_task(6), m.tasks[-1])

    # CT13-03: Exhaust loop when no match.
    def test_ct13_03_find_missing(self):
        self.reject(manager(), '_find_task', (99,), 'Task does not exist.')

    # CT13-04: Skip loop for empty task list.
    def test_ct13_04_find_empty(self):
        self.reject(manager({}), '_find_task', (1,), 'Task does not exist.')

    # CT13-05: Type guard true, short-circuit second operand.
    def test_ct13_05_find_wrong_type(self):
        self.reject(manager(), '_find_task', (True,), 'Invalid task ID.')

    # CT13-06: Type guard false and <=0 true.
    def test_ct13_06_find_nonpositive(self):
        self.reject(manager(), '_find_task', (0,), 'Invalid task ID.')

    # CT13-07: Initial stack node equals target, true branch.
    def test_ct13_07_cycle_same(self):
        self.assertTrue(manager()._would_create_cycle(1, 1))

    # CT13-08: Exhaust stack without finding target.
    def test_ct13_08_cycle_no_path(self):
        self.assertFalse(manager()._would_create_cycle(1, 2))

    # CT13-09: Reach target after multiple pops.
    def test_ct13_09_cycle_deep_path(self):
        self.assertTrue(manager({1:[],2:[3],3:[4],4:[1]})._would_create_cycle(1, 2))

    # CT13-10: Visited check true on repeated node in diamond.
    def test_ct13_10_cycle_shared_node(self):
        self.assertFalse(manager({1:[],2:[3,4],3:[5],4:[5],5:[]})._would_create_cycle(1, 2))

    # CT13-11: Malformed dependency reference fails safely.
    def test_ct13_11_cycle_dangling_ref(self):
        self.reject(manager({1:[],2:[99]}), '_would_create_cycle', (1, 2), 'Task does not exist.')

    # CT13-12: Add a valid dependency to a task without prerequisites.
    def test_ct13_12_add_first(self):
        self.change(manager(), 'add_dependency', 1, 2, [2])

    # CT13-13: Direct self-dependency is invalid.
    def test_ct13_13_self(self):
        self.reject(manager(), 'add_dependency', (1, 1), 'A task cannot depend on itself.')

    # CT13-14: Dependency is in another project.
    def test_ct13_14_cross_project(self):
        self.reject(manager(), 'add_dependency', (1, 6), 'Dependencies must belong to the same project.')

    # CT13-15: Existing dependency cannot be added twice.
    def test_ct13_15_duplicate(self):
        self.reject(manager({1:[2],2:[]}), 'add_dependency', (1, 2), 'Dependency already exists.')

    # CT13-16: Close a path with multiple intermediate nodes.
    def test_ct13_16_indirect_cycle(self):
        self.reject(manager({1:[],2:[3],3:[4],4:[1]}), 'add_dependency', (1, 2), 'Circular dependency detected.')

    # CT13-17: Remove existing sole dependency.
    def test_ct13_17_remove_only(self):
        self.change(manager({1:[2],2:[]}), 'remove_dependency', 1, 2, [])

    # CT13-18: Reject unrecorded dependency without mutating list.
    def test_ct13_18_remove_missing(self):
        self.reject(manager({1:[2],2:[],3:[]}), 'remove_dependency', (1, 3), 'Dependency does not exist.')

    # CT13-19: Reject invalid removal ID.
    def test_ct13_19_remove_invalid_id(self):
        self.reject(manager({1:[2],2:[]}), 'remove_dependency', (1, True), 'Invalid dependency ID.')

    # CT13-20: Integration regression: cannot attach unfinished prerequisite to an In Progress task (US09).
    def test_ct13_20_started_unfinished(self):
        m = manager(statuses={1:"In Progress"})
        self.reject(m, "add_dependency", (1, 2), "Started tasks require completed dependencies.")

    # CT13-21: Adding a completed prerequisite to a started task is permitted.
    def test_ct13_21_started_completed_dependency(self):
        m = manager(statuses={1:"In Progress",2:"Completed"})
        self.change(m, 'add_dependency', 1, 2, [2])

    # CT13-22: remove dependency type nonint true.
    def test_ct13_22_remove_type_true(self):
        self.reject(manager(), 'remove_dependency', (1, "2"), 'Invalid dependency ID.')

    # CT13-23: Type valid, dependency_id <=0 true.
    def test_ct13_23_remove_lte_true(self):
        self.reject(manager(), 'remove_dependency', (1, 0), 'Invalid dependency ID.')

    # CT13-24: Status guard first operand false; normal unfinished prerequisite.
    def test_ct13_24_todo_unfinished(self):
        self.change(manager(), 'add_dependency', 1, 2, [2])

    # CT13-25: First status condition true, second false.
    def test_ct13_25_in_progress_finished(self):
        self.change(manager(statuses={1:"In Progress",2:"Completed"}), 'add_dependency', 1, 2, [2])

if __name__ == "__main__":
    unittest.main()
