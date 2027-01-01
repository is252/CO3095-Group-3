import json
import unittest
from copy import deepcopy
from pathlib import Path
from unittest.mock import patch
from source.data_manager import DataManager
from gp270.test.us17_helpers import (PersistenceAssertions, account, project, task, member, milestone, data, empty, changed, deleted, uk_data)


class TestUS17BVA(PersistenceAssertions, unittest.TestCase):
    # BVA17-01: Reject ('projects', 0, 'name') = 'XX'.
    def test_bva17_01_project_name_2(self):
        self.invalid(changed(('projects', 0, 'name'), 'XX'), 'Invalid length for project name.')

    # BVA17-02: Accept ('projects', 0, 'name') = 'XXX'.
    def test_bva17_02_project_name_3(self):
        self.valid(changed(('projects', 0, 'name'), 'XXX'))

    # BVA17-03: Accept ('projects', 0, 'name') = 'XXXX'.
    def test_bva17_03_project_name_4(self):
        self.valid(changed(('projects', 0, 'name'), 'XXXX'))

    # BVA17-04: Accept ('projects', 0, 'name') = 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'.
    def test_bva17_04_project_name_99(self):
        self.valid(changed(('projects', 0, 'name'), 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'))

    # BVA17-05: Accept ('projects', 0, 'name') = 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'.
    def test_bva17_05_project_name_100(self):
        self.valid(changed(('projects', 0, 'name'), 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'))

    # BVA17-06: Reject ('projects', 0, 'name') = 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'.
    def test_bva17_06_project_name_101(self):
        self.invalid(changed(('projects', 0, 'name'), 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'), 'Invalid length for project name.')

    # BVA17-07: Reject ('tasks', 0, 'name') = 'XX'.
    def test_bva17_07_task_name_2(self):
        self.invalid(changed(('tasks', 0, 'name'), 'XX'), 'Invalid length for task name.')

    # BVA17-08: Accept ('tasks', 0, 'name') = 'XXX'.
    def test_bva17_08_task_name_3(self):
        self.valid(changed(('tasks', 0, 'name'), 'XXX'))

    # BVA17-09: Accept ('tasks', 0, 'name') = 'XXXX'.
    def test_bva17_09_task_name_4(self):
        self.valid(changed(('tasks', 0, 'name'), 'XXXX'))

    # BVA17-10: Accept ('tasks', 0, 'name') = 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'.
    def test_bva17_10_task_name_99(self):
        self.valid(changed(('tasks', 0, 'name'), 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'))

    # BVA17-11: Accept ('tasks', 0, 'name') = 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'.
    def test_bva17_11_task_name_100(self):
        self.valid(changed(('tasks', 0, 'name'), 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'))

    # BVA17-12: Reject ('tasks', 0, 'name') = 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'.
    def test_bva17_12_task_name_101(self):
        self.invalid(changed(('tasks', 0, 'name'), 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'), 'Invalid length for task name.')

    # BVA17-13: Reject ('tasks', 0, 'description') = ''.
    def test_bva17_13_task_description_0(self):
        self.invalid(changed(('tasks', 0, 'description'), ''), 'Invalid length for task description.')

    # BVA17-14: Accept ('tasks', 0, 'description') = 'X'.
    def test_bva17_14_task_description_1(self):
        self.valid(changed(('tasks', 0, 'description'), 'X'))

    # BVA17-15: Accept ('tasks', 0, 'description') = 'XX'.
    def test_bva17_15_task_description_2(self):
        self.valid(changed(('tasks', 0, 'description'), 'XX'))

    # BVA17-16: Accept ('tasks', 0, 'description') = 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'.
    def test_bva17_16_task_description_499(self):
        self.valid(changed(('tasks', 0, 'description'), 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'))

    # BVA17-17: Accept ('tasks', 0, 'description') = 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'.
    def test_bva17_17_task_description_500(self):
        self.valid(changed(('tasks', 0, 'description'), 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'))

    # BVA17-18: Reject ('tasks', 0, 'description') = 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'.
    def test_bva17_18_task_description_501(self):
        self.invalid(changed(('tasks', 0, 'description'), 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'), 'Invalid length for task description.')

    # BVA17-19: Reject ('milestones', 0, 'name') = 'XX'.
    def test_bva17_19_milestone_name_2(self):
        self.invalid(changed(('milestones', 0, 'name'), 'XX'), 'Invalid length for milestone name.')

    # BVA17-20: Accept ('milestones', 0, 'name') = 'XXX'.
    def test_bva17_20_milestone_name_3(self):
        self.valid(changed(('milestones', 0, 'name'), 'XXX'))

    # BVA17-21: Accept ('milestones', 0, 'name') = 'XXXX'.
    def test_bva17_21_milestone_name_4(self):
        self.valid(changed(('milestones', 0, 'name'), 'XXXX'))

    # BVA17-22: Accept ('milestones', 0, 'name') = 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'.
    def test_bva17_22_milestone_name_99(self):
        self.valid(changed(('milestones', 0, 'name'), 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'))

    # BVA17-23: Accept ('milestones', 0, 'name') = 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'.
    def test_bva17_23_milestone_name_100(self):
        self.valid(changed(('milestones', 0, 'name'), 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'))

    # BVA17-24: Reject ('milestones', 0, 'name') = 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'.
    def test_bva17_24_milestone_name_101(self):
        self.invalid(changed(('milestones', 0, 'name'), 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'), 'Invalid length for milestone name.')

    # BVA17-25: Reject ('milestones', 0, 'description') = ''.
    def test_bva17_25_milestone_description_0(self):
        self.invalid(changed(('milestones', 0, 'description'), ''), 'Invalid length for milestone description.')

    # BVA17-26: Accept ('milestones', 0, 'description') = 'X'.
    def test_bva17_26_milestone_description_1(self):
        self.valid(changed(('milestones', 0, 'description'), 'X'))

    # BVA17-27: Accept ('milestones', 0, 'description') = 'XX'.
    def test_bva17_27_milestone_description_2(self):
        self.valid(changed(('milestones', 0, 'description'), 'XX'))

    # BVA17-28: Accept ('milestones', 0, 'description') = 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'.
    def test_bva17_28_milestone_description_499(self):
        self.valid(changed(('milestones', 0, 'description'), 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'))

    # BVA17-29: Accept ('milestones', 0, 'description') = 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'.
    def test_bva17_29_milestone_description_500(self):
        self.valid(changed(('milestones', 0, 'description'), 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'))

    # BVA17-30: Reject ('milestones', 0, 'description') = 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'.
    def test_bva17_30_milestone_description_501(self):
        self.invalid(changed(('milestones', 0, 'description'), 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'), 'Invalid length for milestone description.')

    # BVA17-31: Reject ('tasks', 0, 'subtasks', 0, 'name') = 'XX'.
    def test_bva17_31_subtask_name_2(self):
        self.invalid(changed(('tasks', 0, 'subtasks', 0, 'name'), 'XX'), 'Invalid length for subtask name.')

    # BVA17-32: Accept ('tasks', 0, 'subtasks', 0, 'name') = 'XXX'.
    def test_bva17_32_subtask_name_3(self):
        self.valid(changed(('tasks', 0, 'subtasks', 0, 'name'), 'XXX'))

    # BVA17-33: Accept ('tasks', 0, 'subtasks', 0, 'name') = 'XXXX'.
    def test_bva17_33_subtask_name_4(self):
        self.valid(changed(('tasks', 0, 'subtasks', 0, 'name'), 'XXXX'))

    # BVA17-34: Accept ('tasks', 0, 'subtasks', 0, 'name') = 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'.
    def test_bva17_34_subtask_name_99(self):
        self.valid(changed(('tasks', 0, 'subtasks', 0, 'name'), 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'))

    # BVA17-35: Accept ('tasks', 0, 'subtasks', 0, 'name') = 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'.
    def test_bva17_35_subtask_name_100(self):
        self.valid(changed(('tasks', 0, 'subtasks', 0, 'name'), 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'))

    # BVA17-36: Reject ('tasks', 0, 'subtasks', 0, 'name') = 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'.
    def test_bva17_36_subtask_name_101(self):
        self.invalid(changed(('tasks', 0, 'subtasks', 0, 'name'), 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX'), 'Invalid length for subtask name.')

    # BVA17-37: Reject ('projects', 0, 'budget') = -0.01.
    def test_bva17_37_budget_minus0_01(self):
        self.invalid(changed(('projects', 0, 'budget'), -0.01), 'Project budget must be between 0 and 1000000.')

    # BVA17-38: Accept ('projects', 0, 'budget') = 0.
    def test_bva17_38_budget_0(self):
        self.valid(changed(('projects', 0, 'budget'), 0))

    # BVA17-39: Accept ('projects', 0, 'budget') = 0.01.
    def test_bva17_39_budget_0_01(self):
        self.valid(changed(('projects', 0, 'budget'), 0.01))

    # BVA17-40: Accept ('projects', 0, 'budget') = 999999.99.
    def test_bva17_40_budget_999999_99(self):
        self.valid(changed(('projects', 0, 'budget'), 999999.99))

    # BVA17-41: Accept ('projects', 0, 'budget') = 1000000.
    def test_bva17_41_budget_1000000(self):
        self.valid(changed(('projects', 0, 'budget'), 1000000))

    # BVA17-42: Reject ('projects', 0, 'budget') = 1000000.01.
    def test_bva17_42_budget_1000000_01(self):
        self.invalid(changed(('projects', 0, 'budget'), 1000000.01), 'Project budget must be between 0 and 1000000.')

    # BVA17-43: Reject ('tasks', 0, 'estimated_hours') = -0.01.
    def test_bva17_43_hours_minus0_01(self):
        self.invalid(changed(('tasks', 0, 'estimated_hours'), -0.01), 'Task hours must be greater than 0 and at most 1000.')

    # BVA17-44: Reject ('tasks', 0, 'estimated_hours') = 0.
    def test_bva17_44_hours_0(self):
        self.invalid(changed(('tasks', 0, 'estimated_hours'), 0), 'Task hours must be greater than 0 and at most 1000.')

    # BVA17-45: Accept ('tasks', 0, 'estimated_hours') = 0.01.
    def test_bva17_45_hours_0_01(self):
        self.valid(changed(('tasks', 0, 'estimated_hours'), 0.01))

    # BVA17-46: Accept ('tasks', 0, 'estimated_hours') = 999.99.
    def test_bva17_46_hours_999_99(self):
        self.valid(changed(('tasks', 0, 'estimated_hours'), 999.99))

    # BVA17-47: Accept ('tasks', 0, 'estimated_hours') = 1000.
    def test_bva17_47_hours_1000(self):
        self.valid(changed(('tasks', 0, 'estimated_hours'), 1000))

    # BVA17-48: Reject ('tasks', 0, 'estimated_hours') = 1000.01.
    def test_bva17_48_hours_1000_01(self):
        self.invalid(changed(('tasks', 0, 'estimated_hours'), 1000.01), 'Task hours must be greater than 0 and at most 1000.')

    # BVA17-49: Reject ('backlog', 0, 'priority') = 0.
    def test_bva17_49_priority_0(self):
        self.invalid(changed(('backlog', 0, 'priority'), 0), 'Invalid backlog priority.')

    # BVA17-50: Accept ('backlog', 0, 'priority') = 1.
    def test_bva17_50_priority_1(self):
        self.valid(changed(('backlog', 0, 'priority'), 1))

    # BVA17-51: Accept ('backlog', 0, 'priority') = 2.
    def test_bva17_51_priority_2(self):
        self.valid(changed(('backlog', 0, 'priority'), 2))

    # BVA17-52: Accept ('backlog', 0, 'priority') = 3.
    def test_bva17_52_priority_3(self):
        self.valid(changed(('backlog', 0, 'priority'), 3))

    # BVA17-53: Reject ('backlog', 0, 'priority') = 4.
    def test_bva17_53_priority_4(self):
        self.invalid(changed(('backlog', 0, 'priority'), 4), 'Invalid backlog priority.')

    # BVA17-54: Reject ('tasks', 0, 'deadline') = '2026-11-30'.
    def test_bva17_54_deadline_0(self):
        self.invalid(changed(('tasks', 0, 'deadline'), '2026-11-30'), 'Task deadline is outside the project.')

    # BVA17-55: Accept ('tasks', 0, 'deadline') = '2026-12-01'.
    def test_bva17_55_deadline_1(self):
        self.valid(changed(('tasks', 0, 'deadline'), '2026-12-01'))

    # BVA17-56: Accept ('tasks', 0, 'deadline') = '2026-12-02'.
    def test_bva17_56_deadline_2(self):
        self.valid(changed(('tasks', 0, 'deadline'), '2026-12-02'))

    # BVA17-57: Accept ('tasks', 0, 'deadline') = '2026-12-30'.
    def test_bva17_57_deadline_3(self):
        self.valid(changed(('tasks', 0, 'deadline'), '2026-12-30'))

    # BVA17-58: Accept ('tasks', 0, 'deadline') = '2026-12-31'.
    def test_bva17_58_deadline_4(self):
        self.valid(changed(('tasks', 0, 'deadline'), '2026-12-31'))

    # BVA17-59: Reject ('tasks', 0, 'deadline') = '2027-01-01'.
    def test_bva17_59_deadline_5(self):
        self.invalid(changed(('tasks', 0, 'deadline'), '2027-01-01'), 'Task deadline is outside the project.')

    # BVA17-60: Reject ('milestones', 0, 'target_date') = '2026-11-30'.
    def test_bva17_60_milestone_0(self):
        self.invalid(changed(('milestones', 0, 'target_date'), '2026-11-30'), 'Milestone target date is outside the project.')

    # BVA17-61: Accept ('milestones', 0, 'target_date') = '2026-12-01'.
    def test_bva17_61_milestone_1(self):
        self.valid(changed(('milestones', 0, 'target_date'), '2026-12-01'))

    # BVA17-62: Accept ('milestones', 0, 'target_date') = '2026-12-02'.
    def test_bva17_62_milestone_2(self):
        self.valid(changed(('milestones', 0, 'target_date'), '2026-12-02'))

    # BVA17-63: Accept ('milestones', 0, 'target_date') = '2026-12-30'.
    def test_bva17_63_milestone_3(self):
        self.valid(changed(('milestones', 0, 'target_date'), '2026-12-30'))

    # BVA17-64: Accept ('milestones', 0, 'target_date') = '2026-12-31'.
    def test_bva17_64_milestone_4(self):
        self.valid(changed(('milestones', 0, 'target_date'), '2026-12-31'))

    # BVA17-65: Reject ('milestones', 0, 'target_date') = '2027-01-01'.
    def test_bva17_65_milestone_5(self):
        self.invalid(changed(('milestones', 0, 'target_date'), '2027-01-01'), 'Milestone target date is outside the project.')

    # BVA17-66: Reject ('users', 0, 'salt') = 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'.
    def test_bva17_66_salt_31(self):
        self.invalid(changed(('users', 0, 'salt'), 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'), 'Invalid password salt.')

    # BVA17-67: Accept ('users', 0, 'salt') = 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'.
    def test_bva17_67_salt_32(self):
        self.valid(changed(('users', 0, 'salt'), 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'))

    # BVA17-68: Reject ('users', 0, 'salt') = 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'.
    def test_bva17_68_salt_33(self):
        self.invalid(changed(('users', 0, 'salt'), 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'), 'Invalid password salt.')

    # BVA17-69: Reject ('users', 0, 'password_hash') = 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'.
    def test_bva17_69_hash_63(self):
        self.invalid(changed(('users', 0, 'password_hash'), 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'), 'Invalid password hash.')

    # BVA17-70: Accept ('users', 0, 'password_hash') = 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'.
    def test_bva17_70_hash_64(self):
        self.valid(changed(('users', 0, 'password_hash'), 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'))

    # BVA17-71: Reject ('users', 0, 'password_hash') = 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'.
    def test_bva17_71_hash_65(self):
        self.invalid(changed(('users', 0, 'password_hash'), 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'), 'Invalid password hash.')

    # BVA17-72: Reject ('projects', 0, 'project_id') = 0.
    def test_bva17_72_negative_id(self):
        self.invalid(changed(('projects', 0, 'project_id'), 0), 'Invalid ID in projects.')

    # BVA17-73: Reject ('tasks', 0, 'dependencies') = [0].
    def test_bva17_73_bad_dependency(self):
        self.invalid(changed(('tasks', 0, 'dependencies'), [0]), 'Invalid ID in task dependencies.')

    # BVA17-74: Reject ('team_members', 0, 'available_hours') = -1.
    def test_bva17_74_member_negative_hours(self):
        self.invalid(changed(('team_members', 0, 'available_hours'), -1), 'Available hours cannot be negative.')

    # BVA17-75: Zero availability with matching false flag.
    def test_bva17_75_member_zero(self):
        d=data(); d["team_members"][0].update(available_hours=0,available=False)
        self.valid(d)

    # BVA17-76: Accept ('team_members', 0, 'available_hours') = 0.01.
    def test_bva17_76_member_positive_small(self):
        self.valid(changed(('team_members', 0, 'available_hours'), 0.01))

    # BVA17-77: Reject ('users', 0, 'username') = 'Ab'.
    def test_bva17_77_username_short(self):
        self.invalid(changed(('users', 0, 'username'), 'Ab'), 'Invalid registered username.')

    # BVA17-78: Three-character registered username and matching member.
    def test_bva17_78_username_min(self):
        d=data(); d["users"][0]["username"]="Ann"; d["team_members"][0]["username"]="Ann"
        self.valid(d)

    # BVA17-79: Four-character registered username.
    def test_bva17_79_username_above_min(self):
        d=data(); d["users"][0]["username"]="Anne"; d["team_members"][0]["username"]="Anne"
        self.valid(d)

    # BVA17-80: Valid empty dataset.
    def test_bva17_80_empty(self):
        self.roundtrip(empty())

if __name__ == "__main__":
    unittest.main()
