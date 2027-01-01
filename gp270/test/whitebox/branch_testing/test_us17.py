import json
import unittest
from copy import deepcopy
from pathlib import Path
from unittest.mock import patch
from source.data_manager import DataManager
from gp270.test.us17_helpers import (PersistenceAssertions, account, project, task, member, milestone, data, empty, changed, deleted, uk_data)


class TestUS17BT(PersistenceAssertions, unittest.TestCase):
    # BT17-01: Exercise branch outcome: Valid data with only the three core collections.
    def test_bt17_01_valid_core(self):
        self.roundtrip(data(False))

    # BT17-02: Exercise branch outcome: Valid data with known optional collections.
    def test_bt17_02_valid_full(self):
        self.roundtrip(data())

    # BT17-03: Exercise branch outcome: Valid empty dataset.
    def test_bt17_03_empty(self):
        self.roundtrip(empty())

    # BT17-04: Exercise branch outcome: Preserve JSON-compatible future collections and Unicode text (new bug and budget shapes).
    def test_bt17_04_preserve_unknown(self):
        d = data()
        d["bugs"] = [{"bug_id":1,"title":"Défaut","description":"Issue","project_id":1,"severity":"High"}]
        d["budgets"] = [{"project_id":1,"allocated_budget":100,"expenditure":10}]
        d["test_results"] = [{"result_id":1,"task_id":1,"test_id":"EP05-01","outcome":"Passed"}]
        d["future"] = {"values":[None, True, 7, "日本語"]}
        self.roundtrip(d)

    # BT17-05: Exercise branch outcome: Reject non-dictionary root.
    def test_bt17_05_non_dict(self):
        self.invalid([], "Project data must be a dictionary.")

    # BT17-06: Exercise branch outcome: Missing core collection projects.
    def test_bt17_06_missing_projects(self):
        self.invalid(deleted(('projects',)), 'projects must be a list.')

    # BT17-07: Exercise branch outcome: Reject ('projects',) = {}.
    def test_bt17_07_wrong_projects(self):
        self.invalid(changed(('projects',), {}), 'projects must be a list.')

    # BT17-08: Exercise branch outcome: Missing core collection tasks.
    def test_bt17_08_missing_tasks(self):
        self.invalid(deleted(('tasks',)), 'tasks must be a list.')

    # BT17-09: Exercise branch outcome: Reject ('tasks',) = {}.
    def test_bt17_09_wrong_tasks(self):
        self.invalid(changed(('tasks',), {}), 'tasks must be a list.')

    # BT17-10: Exercise branch outcome: Missing core collection team_members.
    def test_bt17_10_missing_team_members(self):
        self.invalid(deleted(('team_members',)), 'team_members must be a list.')

    # BT17-11: Exercise branch outcome: Reject ('team_members',) = {}.
    def test_bt17_11_wrong_team_members(self):
        self.invalid(changed(('team_members',), {}), 'team_members must be a list.')

    # BT17-12: Exercise branch outcome: Unsupported object cannot be saved.
    def test_bt17_12_non_json(self):
        d=data(); d["future"]={1,2}
        self.invalid(d, "Data must contain valid JSON values.")

    # BT17-13: Exercise branch outcome: Tuple and non-string keys would change value on JSON conversion.
    def test_bt17_13_lossy_json(self):
        for value in ((1,2), {1:"x"}):
            with self.subTest(value=value):
                d=data(); d["future"]=value
                self.invalid(d, "Data must contain valid JSON values.")

    # BT17-14: Exercise branch outcome: Reject nonfinite numbers including nested values.
    def test_bt17_14_nonfinite(self):
        for value in (float("nan"),float("inf"),float("-inf")):
            with self.subTest(value=value):
                self.invalid(changed(("projects",0,"budget"),value), "Data must contain valid JSON values.")

    # BT17-15: Exercise branch outcome: Reject a cyclic Python container rather than looping.
    def test_bt17_15_recursive(self):
        d=data(); d["extra"]=d
        self.invalid(d, "Data must contain valid JSON values.")

    # BT17-16: Exercise branch outcome: Reject plaintext password fields anywhere, case insensitive.
    def test_bt17_16_plaintext(self):
        d=data(); d["future"]=[{"nested":{"PASSWORD":"example"}}]
        self.invalid(d, "Plaintext password fields must not be saved.")

    # BT17-17: Exercise branch outcome: Reject ('projects', 0) = 0.
    def test_bt17_17_record_not_dict(self):
        self.invalid(changed(('projects', 0), 0), 'Invalid record in projects.')

    # BT17-18: Exercise branch outcome: Missing required field.
    def test_bt17_18_missing_field(self):
        self.invalid(deleted(("tasks",0,"description")), "Missing description in tasks.")

    # BT17-19: Exercise branch outcome: Reject ('projects', 0, 'project_id') = True.
    def test_bt17_19_bool_id(self):
        self.invalid(changed(('projects', 0, 'project_id'), True), 'Invalid project_id in projects.')

    # BT17-20: Exercise branch outcome: Reject ('projects', 0, 'project_id') = 0.
    def test_bt17_20_negative_id(self):
        self.invalid(changed(('projects', 0, 'project_id'), 0), 'Invalid ID in projects.')

    # BT17-21: Exercise branch outcome: Reject ('projects', 1, 'project_id') = 1.
    def test_bt17_21_duplicate_id(self):
        self.invalid(changed(('projects', 1, 'project_id'), 1), 'Duplicate ID in projects.')

    # BT17-22: Exercise branch outcome: Reject ('projects', 0, 'name') = 'ab'.
    def test_bt17_22_short_project_name(self):
        self.invalid(changed(('projects', 0, 'name'), 'ab'), 'Invalid length for project name.')

    # BT17-23: Exercise branch outcome: Reject ('projects', 0, 'name') = '@project'.
    def test_bt17_23_project_bad_start(self):
        self.invalid(changed(('projects', 0, 'name'), '@project'), 'Project name must begin with a letter or number.')

    # BT17-24: Exercise branch outcome: Reject ('projects', 1, 'name') = ' first PROJECT '.
    def test_bt17_24_duplicate_project_name(self):
        self.invalid(changed(('projects', 1, 'name'), ' first PROJECT '), 'Duplicate project name.')

    # BT17-25: Exercise branch outcome: Reject ('projects', 0, 'budget') = -1.
    def test_bt17_25_budget_negative(self):
        self.invalid(changed(('projects', 0, 'budget'), -1), 'Project budget must be between 0 and 1000000.')

    # BT17-26: Exercise branch outcome: Reject ('projects', 0, 'budget') = 1000001.
    def test_bt17_26_budget_large(self):
        self.invalid(changed(('projects', 0, 'budget'), 1000001), 'Project budget must be between 0 and 1000000.')

    # BT17-27: Exercise branch outcome: Reject ('projects', 0, 'priority') = 'Urgent'.
    def test_bt17_27_project_priority(self):
        self.invalid(changed(('projects', 0, 'priority'), 'Urgent'), 'Invalid project priority.')

    # BT17-28: Exercise branch outcome: Reject ('projects', 0, 'status') = 'Paused'.
    def test_bt17_28_project_status(self):
        self.invalid(changed(('projects', 0, 'status'), 'Paused'), 'Invalid project status.')

    # BT17-29: Exercise branch outcome: Reject ('projects', 0, 'start_date') = '2026-13-01'.
    def test_bt17_29_invalid_date(self):
        self.invalid(changed(('projects', 0, 'start_date'), '2026-13-01'), 'Invalid date: expected %Y-%m-%d.')

    # BT17-30: Exercise branch outcome: Reject ('projects', 0, 'start_date') = '2026-12-1'.
    def test_bt17_30_noncanonical_date(self):
        self.invalid(changed(('projects', 0, 'start_date'), '2026-12-1'), 'Invalid date: expected %Y-%m-%d.')

    # BT17-31: Exercise branch outcome: Reject ('projects', 0, 'end_date') = '2026-11-30'.
    def test_bt17_31_reversed_date(self):
        self.invalid(changed(('projects', 0, 'end_date'), '2026-11-30'), 'Project end date precedes its start date.')

    # BT17-32: Exercise branch outcome: Explicit UK date configuration matches Reda’s revised format.
    def test_bt17_32_uk_date(self):
        self.dm=DataManager(self.path,date_format="%d/%m/%Y")
        self.roundtrip(uk_data())

    # BT17-33: Exercise branch outcome: Reject date format outside supported choices.
    def test_bt17_33_unsupported_format(self):
        with self.assertRaisesRegex(ValueError,"Unsupported date format"):
            DataManager(self.path,date_format="%m/%d/%Y")

    # BT17-34: Exercise branch outcome: Reject ('team_members', 0, 'username') = '  '.
    def test_bt17_34_member_username(self):
        self.invalid(changed(('team_members', 0, 'username'), '  '), 'Invalid length for member username.')

    # BT17-35: Exercise branch outcome: Reject ('team_members', 0, 'role') = ''.
    def test_bt17_35_member_role(self):
        self.invalid(changed(('team_members', 0, 'role'), ''), 'Invalid length for member role.')

    # BT17-36: Exercise branch outcome: Reject ('team_members', 1, 'username') = 'ALICE'.
    def test_bt17_36_member_duplicate(self):
        self.invalid(changed(('team_members', 1, 'username'), 'ALICE'), 'Duplicate team member username.')

    # BT17-37: Exercise branch outcome: Reject ('team_members', 0, 'available_hours') = -1.
    def test_bt17_37_member_negative_hours(self):
        self.invalid(changed(('team_members', 0, 'available_hours'), -1), 'Available hours cannot be negative.')

    # BT17-38: Exercise branch outcome: Reject ('team_members', 0, 'available') = False.
    def test_bt17_38_member_inconsistent(self):
        self.invalid(changed(('team_members', 0, 'available'), False), 'Inconsistent member availability.')

    # BT17-39: Exercise branch outcome: Reject ('team_members', 0, 'skills') = [12].
    def test_bt17_39_member_skill_type(self):
        self.invalid(changed(('team_members', 0, 'skills'), [12]), 'team member skill must be text.')

    # BT17-40: Exercise branch outcome: Reject ('team_members', 0, 'skills') = ['Python', ' Python '].
    def test_bt17_40_member_duplicate_skill(self):
        self.invalid(changed(('team_members', 0, 'skills'), ['Python', ' Python ']), 'Duplicate team member skill.')

    # BT17-41: Exercise branch outcome: Reject ('team_members', 0, 'project_ids') = [True].
    def test_bt17_41_member_invalid_project(self):
        self.invalid(changed(('team_members', 0, 'project_ids'), [True]), 'Invalid ID in member project IDs.')

    # BT17-42: Exercise branch outcome: Reject ('team_members', 0, 'project_ids') = [99].
    def test_bt17_42_member_unknown_project(self):
        self.invalid(changed(('team_members', 0, 'project_ids'), [99]), 'Unknown ID in member project IDs.')

    # BT17-43: Exercise branch outcome: Reject ('team_members', 0, 'project_ids') = [1, 1].
    def test_bt17_43_member_duplicate_project(self):
        self.invalid(changed(('team_members', 0, 'project_ids'), [1, 1]), 'Duplicate ID in member project IDs.')

    # BT17-44: Exercise branch outcome: Regression: US01/US05 lower() accepts Straße and Strasse as distinct accounts and members.
    def test_bt17_44_unicode_identity(self):
        d=data(); d["users"]=[account("Straße","a@example.com"),account("Strasse","b@example.com")]
        d["team_members"][0]["username"]="Straße"; d["team_members"][1]["username"]="Strasse"
        self.roundtrip(d)

    # BT17-45: Exercise branch outcome: Integration regression: when users are included, a member must refer to a registered user.
    def test_bt17_45_unknown_account(self):
        d=data(); d["team_members"][0]["username"]="Unregistered"
        self.invalid(d, "Team member references an unknown user account.")

    # BT17-46: Exercise branch outcome: Reject ('tasks', 0, 'project_id') = 99.
    def test_bt17_46_task_project(self):
        self.invalid(changed(('tasks', 0, 'project_id'), 99), 'Task references an unknown project.')

    # BT17-47: Exercise branch outcome: Reject ('tasks', 0, 'name') = 'ab'.
    def test_bt17_47_task_name(self):
        self.invalid(changed(('tasks', 0, 'name'), 'ab'), 'Invalid length for task name.')

    # BT17-48: Exercise branch outcome: Reject ('tasks', 0, 'description') = ''.
    def test_bt17_48_task_desc(self):
        self.invalid(changed(('tasks', 0, 'description'), ''), 'Invalid length for task description.')

    # BT17-49: Exercise branch outcome: Reject ('tasks', 1, 'name') = 'task 1'.
    def test_bt17_49_task_duplicate_name(self):
        self.invalid(changed(('tasks', 1, 'name'), 'task 1'), 'Duplicate task name within the project.')

    # BT17-50: Exercise branch outcome: Reject ('tasks', 0, 'priority') = 'Urgent'.
    def test_bt17_50_task_priority(self):
        self.invalid(changed(('tasks', 0, 'priority'), 'Urgent'), 'Invalid task priority.')

    # BT17-51: Exercise branch outcome: Reject ('tasks', 0, 'status') = 'Paused'.
    def test_bt17_51_task_status(self):
        self.invalid(changed(('tasks', 0, 'status'), 'Paused'), 'Invalid task status.')

    # BT17-52: Exercise branch outcome: Reject ('projects', 0, 'status') = 'Archived'.
    def test_bt17_52_archived_unfinished(self):
        self.invalid(changed(('projects', 0, 'status'), 'Archived'), 'Archived project contains an unfinished task.')

    # BT17-53: Exercise branch outcome: Reject ('tasks', 0, 'estimated_hours') = 0.
    def test_bt17_53_task_zero_hours(self):
        self.invalid(changed(('tasks', 0, 'estimated_hours'), 0), 'Task hours must be greater than 0 and at most 1000.')

    # BT17-54: Exercise branch outcome: Reject ('tasks', 0, 'estimated_hours') = 1001.
    def test_bt17_54_task_hours_large(self):
        self.invalid(changed(('tasks', 0, 'estimated_hours'), 1001), 'Task hours must be greater than 0 and at most 1000.')

    # BT17-55: Exercise branch outcome: Reject ('tasks', 0, 'deadline') = '2026-11-30'.
    def test_bt17_55_task_deadline_before(self):
        self.invalid(changed(('tasks', 0, 'deadline'), '2026-11-30'), 'Task deadline is outside the project.')

    # BT17-56: Exercise branch outcome: Reject ('tasks', 0, 'deadline') = '2027-01-01'.
    def test_bt17_56_task_deadline_after(self):
        self.invalid(changed(('tasks', 0, 'deadline'), '2027-01-01'), 'Task deadline is outside the project.')

    # BT17-57: Exercise branch outcome: Reject ('tasks', 0, 'required_skills') = ['  '].
    def test_bt17_57_task_skill(self):
        self.invalid(changed(('tasks', 0, 'required_skills'), ['  ']), 'Invalid length for required skill.')

    # BT17-58: Exercise branch outcome: Reject ('tasks', 0, 'assigned_member') = 99.
    def test_bt17_58_assigned_unknown(self):
        self.invalid(changed(('tasks', 0, 'assigned_member'), 99), 'Task references an unknown team member.')

    # BT17-59: Exercise branch outcome: Reject ('tasks', 2, 'assigned_member') = 2.
    def test_bt17_59_assigned_not_in_project(self):
        self.invalid(changed(('tasks', 2, 'assigned_member'), 2), 'Assigned member does not belong to the project.')

    # BT17-60: Exercise branch outcome: Reject ('tasks', 0, 'status') = 'Completed'.
    def test_bt17_60_completed_unassigned(self):
        self.invalid(changed(('tasks', 0, 'status'), 'Completed'), 'Completed task has no assigned member.')

    # BT17-61: Exercise branch outcome: Completed task with an assigned member and no unfinished dependencies.
    def test_bt17_61_assigned_complete(self):
        d=data(); d["tasks"][0].update(status="Completed",assigned_member=1)
        self.roundtrip(d)

    # BT17-62: Exercise branch outcome: Reject ('tasks', 0, 'dependencies') = [99].
    def test_bt17_62_unknown_dependency(self):
        self.invalid(changed(('tasks', 0, 'dependencies'), [99]), 'Unknown ID in task dependencies.')

    # BT17-63: Exercise branch outcome: Reject ('tasks', 0, 'dependencies') = [0].
    def test_bt17_63_bad_dependency(self):
        self.invalid(changed(('tasks', 0, 'dependencies'), [0]), 'Invalid ID in task dependencies.')

    # BT17-64: Exercise branch outcome: Reject ('tasks', 1, 'dependencies') = [1, 1].
    def test_bt17_64_duplicate_dependency(self):
        self.invalid(changed(('tasks', 1, 'dependencies'), [1, 1]), 'Duplicate ID in task dependencies.')

    # BT17-65: Exercise branch outcome: Reject ('tasks', 0, 'dependencies') = [3].
    def test_bt17_65_cross_dependency(self):
        self.invalid(changed(('tasks', 0, 'dependencies'), [3]), 'Cross-project dependency detected.')

    # BT17-66: Exercise branch outcome: Reject ('tasks', 0, 'dependencies') = [1].
    def test_bt17_66_self_cycle(self):
        self.invalid(changed(('tasks', 0, 'dependencies'), [1]), 'Circular task dependency detected.')

    # BT17-67: Exercise branch outcome: Reject ('tasks', 0, 'dependencies') = [2].
    def test_bt17_67_mutual_cycle(self):
        self.invalid(changed(('tasks', 0, 'dependencies'), [2]), 'Circular task dependency detected.')

    # BT17-68: Exercise branch outcome: Integration regression: US09 disallows starting a task with unfinished dependencies.
    def test_bt17_68_started_unfinished(self):
        d=data(); d["tasks"][1]["status"]="In Progress"
        self.invalid(d, "Started task has an unfinished dependency.")

    # BT17-69: Exercise branch outcome: Integration regression: US09 disallows completing a task with unfinished dependencies.
    def test_bt17_69_completed_unfinished(self):
        d=data(); d["tasks"][1].update(status="Completed",assigned_member=1)
        self.invalid(d, "Started task has an unfinished dependency.")

    # BT17-70: Exercise branch outcome: A started task whose dependency is completed is valid.
    def test_bt17_70_started_finished_dependency(self):
        d=data(); d["tasks"][0].update(status="Completed",assigned_member=1); d["tasks"][1]["status"]="In Progress"
        self.valid(d)

    # BT17-71: Exercise branch outcome: Reject ('tasks', 0, 'subtasks') = {}.
    def test_bt17_71_wrong_subtasks(self):
        self.invalid(changed(('tasks', 0, 'subtasks'), {}), 'subtasks must be a list.')

    # BT17-72: Exercise branch outcome: Reject ('tasks', 0, 'subtasks', 0, 'parent_task_id') = 2.
    def test_bt17_72_subtask_parent(self):
        self.invalid(changed(('tasks', 0, 'subtasks', 0, 'parent_task_id'), 2), 'Invalid subtask parent.')

    # BT17-73: Exercise branch outcome: Reject ('tasks', 0, 'subtasks', 0, 'name') = 'ab'.
    def test_bt17_73_subtask_name(self):
        self.invalid(changed(('tasks', 0, 'subtasks', 0, 'name'), 'ab'), 'Invalid length for subtask name.')

    # BT17-74: Exercise branch outcome: Reject ('tasks', 0, 'subtasks', 0, 'status') = 'Unknown'.
    def test_bt17_74_subtask_status(self):
        self.invalid(changed(('tasks', 0, 'subtasks', 0, 'status'), 'Unknown'), 'Invalid subtask status.')

    # BT17-75: Exercise branch outcome: Reject ('users',) = {}.
    def test_bt17_75_users_type(self):
        self.invalid(changed(('users',), {}), 'Users must be a list.')

    # BT17-76: Exercise branch outcome: Reject ('users', 0, 'username') = 'Ab'.
    def test_bt17_76_username_short(self):
        self.invalid(changed(('users', 0, 'username'), 'Ab'), 'Invalid registered username.')

    # BT17-77: Exercise branch outcome: Reject ('users', 0, 'username') = 'A!b'.
    def test_bt17_77_username_symbol(self):
        self.invalid(changed(('users', 0, 'username'), 'A!b'), 'Invalid registered username.')

    # BT17-78: Exercise branch outcome: Reject ('users', 0, 'email') = ' '.
    def test_bt17_78_email_blank(self):
        self.invalid(changed(('users', 0, 'email'), ' '), 'Invalid registered email.')

    # BT17-79: Exercise branch outcome: Reject ('users', 0, 'email') = 'alice.example.com'.
    def test_bt17_79_email_no_at(self):
        self.invalid(changed(('users', 0, 'email'), 'alice.example.com'), 'Invalid registered email.')

    # BT17-80: Exercise branch outcome: Reject ('users', 0, 'email') = 'alice@example'.
    def test_bt17_80_email_no_dot(self):
        self.invalid(changed(('users', 0, 'email'), 'alice@example'), 'Invalid registered email.')

    # BT17-81: Exercise branch outcome: Reject ('users', 1, 'username') = 'ALICE'.
    def test_bt17_81_duplicate_username(self):
        self.invalid(changed(('users', 1, 'username'), 'ALICE'), 'Duplicate registered username or email.')

    # BT17-82: Exercise branch outcome: Reject ('users', 1, 'email') = 'ALICE@EXAMPLE.COM'.
    def test_bt17_82_duplicate_email(self):
        self.invalid(changed(('users', 1, 'email'), 'ALICE@EXAMPLE.COM'), 'Duplicate registered username or email.')

    # BT17-83: Exercise branch outcome: Reject ('users', 0, 'salt') = 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'.
    def test_bt17_83_short_salt(self):
        self.invalid(changed(('users', 0, 'salt'), 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'), 'Invalid password salt.')

    # BT17-84: Exercise branch outcome: Reject ('users', 0, 'salt') = 'zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz'.
    def test_bt17_84_nonhex_salt(self):
        self.invalid(changed(('users', 0, 'salt'), 'zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz'), 'Invalid password salt.')

    # BT17-85: Exercise branch outcome: Reject ('users', 0, 'password_hash') = 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'.
    def test_bt17_85_short_hash(self):
        self.invalid(changed(('users', 0, 'password_hash'), 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'), 'Invalid password hash.')

    # BT17-86: Exercise branch outcome: Reject ('users', 0, 'password_hash') = 'zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz'.
    def test_bt17_86_nonhex_hash(self):
        self.invalid(changed(('users', 0, 'password_hash'), 'zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz'), 'Invalid password hash.')

    # BT17-87: Exercise branch outcome: Reject ('backlog', 0, 'type') = 'Task'.
    def test_bt17_87_backlog_type(self):
        self.invalid(changed(('backlog', 0, 'type'), 'Task'), 'Invalid backlog item type.')

    # BT17-88: Exercise branch outcome: Reject ('backlog', 0, 'title') = ''.
    def test_bt17_88_backlog_title(self):
        self.invalid(changed(('backlog', 0, 'title'), ''), 'Invalid length for backlog title.')

    # BT17-89: Exercise branch outcome: Reject ('backlog', 0, 'description') = ''.
    def test_bt17_89_backlog_description(self):
        self.invalid(changed(('backlog', 0, 'description'), ''), 'Invalid length for backlog description.')

    # BT17-90: Exercise branch outcome: Reject ('backlog', 0, 'priority') = False.
    def test_bt17_90_backlog_priority_wrong(self):
        self.invalid(changed(('backlog', 0, 'priority'), False), 'Invalid backlog priority.')

    # BT17-91: Exercise branch outcome: Reject ('backlog', 0, 'priority') = 4.
    def test_bt17_91_backlog_priority_range(self):
        self.invalid(changed(('backlog', 0, 'priority'), 4), 'Invalid backlog priority.')

    # BT17-92: Exercise branch outcome: Priority optional for backlog items.
    def test_bt17_92_backlog_without_priority(self):
        self.valid(deleted(("backlog",0,"priority")))

    # BT17-93: Exercise branch outcome: Reject ('acceptance_criteria',) = [].
    def test_bt17_93_criteria_non_dict(self):
        self.invalid(changed(('acceptance_criteria',), []), 'Acceptance criteria must be a dictionary.')

    # BT17-94: Exercise branch outcome: Reject ('acceptance_criteria', 'US05') = 'text'.
    def test_bt17_94_criteria_not_list(self):
        self.invalid(changed(('acceptance_criteria', 'US05'), 'text'), 'Acceptance criteria must be lists.')

    # BT17-95: Exercise branch outcome: Reject ('acceptance_criteria', 'US05') = [''].
    def test_bt17_95_criteria_blank(self):
        self.invalid(changed(('acceptance_criteria', 'US05'), ['']), 'Invalid length for acceptance criterion.')

    # BT17-96: Exercise branch outcome: Reject ('acceptance_criteria',) = {' ': ['Something']}.
    def test_bt17_96_criteria_id(self):
        self.invalid(changed(('acceptance_criteria',), {' ': ['Something']}), 'Invalid length for user story ID.')

    # BT17-97: Exercise branch outcome: Reject ('milestones', 0, 'project_id') = 99.
    def test_bt17_97_milestone_project(self):
        self.invalid(changed(('milestones', 0, 'project_id'), 99), 'Milestone references an unknown project.')

    # BT17-98: Exercise branch outcome: Reject ('milestones', 0, 'name') = 'ab'.
    def test_bt17_98_milestone_name(self):
        self.invalid(changed(('milestones', 0, 'name'), 'ab'), 'Invalid length for milestone name.')

    # BT17-99: Exercise branch outcome: Reject ('milestones', 0, 'description') = ''.
    def test_bt17_99_milestone_desc(self):
        self.invalid(changed(('milestones', 0, 'description'), ''), 'Invalid length for milestone description.')

    # BT17-100: Exercise branch outcome: Duplicate milestone name in same project.
    def test_bt17_100_milestone_duplicate(self):
        d=data(); d["milestones"].append(milestone(2))
        self.invalid(d,"Duplicate milestone name.")

    # BT17-101: Exercise branch outcome: Reject ('milestones', 0, 'target_date') = '2027-01-01'.
    def test_bt17_101_milestone_date(self):
        self.invalid(changed(('milestones', 0, 'target_date'), '2027-01-01'), 'Milestone target date is outside the project.')

    # BT17-102: Exercise branch outcome: Reject ('milestones', 0, 'status') = 'Unknown'.
    def test_bt17_102_milestone_status(self):
        self.invalid(changed(('milestones', 0, 'status'), 'Unknown'), 'Invalid milestone status.')

    # BT17-103: Exercise branch outcome: Reject ('bookmarks',) = {}.
    def test_bt17_103_bookmarks_type(self):
        self.invalid(changed(('bookmarks',), {}), 'bookmarks must be a list.')

    # BT17-104: Exercise branch outcome: Reject ('history',) = {}.
    def test_bt17_104_history_type(self):
        self.invalid(changed(('history',), {}), 'history must be a list.')

    # BT17-105: Exercise branch outcome: Snapshot is deeply independent of live lists and records.
    def test_bt17_105_collect_copy(self):
        d=data(); saved=self.dm.collect_data(d)
        self.assertEqual(saved,d); self.assertIsNot(saved,d)
        saved["projects"][0]["name"]="Changed"
        self.assertEqual(d["projects"][0]["name"],"First project")

    # BT17-106: Exercise branch outcome: collect_data must reject invalid input.
    def test_bt17_106_collect_invalid(self):
        with self.assertRaises(ValueError):
            self.dm.collect_data({})

    # BT17-107: Exercise branch outcome: Restore lists and dictionaries in place; no snapshot aliasing.
    def test_bt17_107_restore_success(self):
        d=data(); targets=self.targets(); targets["acceptance_criteria"]={"old":[]}
        self.restored(d,targets)

    # BT17-108: Exercise branch outcome: Clear preexisting shared lists with empty save.
    def test_bt17_108_restore_empty(self):
        self.restored(empty(),self.targets())

    # BT17-109: Exercise branch outcome: Invalid stored data does not modify targets.
    def test_bt17_109_restore_invalid_data(self):
        self.invalid_restore({},self.targets())

    # BT17-110: Exercise branch outcome: Reject malformed restore targets.
    def test_bt17_110_restore_not_dict(self):
        self.invalid_restore(data(),[])

    # BT17-111: Exercise branch outcome: Missing a core restore target.
    def test_bt17_111_restore_missing_target(self):
        targets=self.targets(); del targets["tasks"]
        self.invalid_restore(data(),targets)

    # BT17-112: Exercise branch outcome: Requested target absent from snapshot.
    def test_bt17_112_restore_missing_saved(self):
        targets=self.targets(); targets["unknown"]=[]
        self.invalid_restore(data(),targets)

    # BT17-113: Exercise branch outcome: Reject mismatched target type before changing any lists.
    def test_bt17_113_restore_type(self):
        targets=self.targets(); targets["team_members"]={}
        self.invalid_restore(data(),targets)

    # BT17-114: Exercise branch outcome: Reject two target names using same list object.
    def test_bt17_114_restore_alias(self):
        targets=self.targets(); targets["tasks"]=targets["projects"]
        self.invalid_restore(data(),targets)

    # BT17-115: Exercise branch outcome: Failed validation does not overwrite previous good file.
    def test_bt17_115_invalid_save(self):
        self.invalid_save(changed(("tasks",0,"dependencies"),[99]))

    # BT17-116: Exercise branch outcome: Second successful save replaces old file.
    def test_bt17_116_overwrite(self):
        self.dm.save_data(empty()); self.roundtrip(data())

    # BT17-117: Exercise branch outcome: Injected os.replace error preserves previous file and cleans temp.
    def test_bt17_117_replace_failure(self):
        self.dm.save_data(empty()); before=self.path.read_bytes()
        with patch("source.data_manager.os.replace",side_effect=OSError("simulated")):
            with self.assertRaises(OSError):
                self.dm.save_data(data())
        self.assertEqual(self.path.read_bytes(),before)
        self.assertEqual(list(self.path.parent.glob("*.tmp")),[])

    # BT17-118: Exercise branch outcome: Injected dump error preserves original and cleans temporary file.
    def test_bt17_118_write_failure(self):
        self.dm.save_data(empty()); before=self.path.read_bytes()
        with patch("source.data_manager.json.dump",side_effect=OSError("simulated")):
            with self.assertRaises(OSError):
                self.dm.save_data(data())
        self.assertEqual(self.path.read_bytes(),before)
        self.assertEqual(list(self.path.parent.glob("*.tmp")),[])

    # BT17-119: Exercise branch outcome: File creation failure before temporary_path is assigned.
    def test_bt17_119_temp_creation_failure(self):
        with patch("source.data_manager.NamedTemporaryFile",side_effect=OSError("simulated")):
            with self.assertRaises(OSError):
                self.dm.save_data(data())
        self.assertFalse(self.path.exists())
        self.assertEqual(list(self.path.parent.glob("*.tmp")),[])

    # BT17-120: Exercise branch outcome: Loading a nonexistent file raises FileNotFoundError.
    def test_bt17_120_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            self.dm.load_data()

    # BT17-121: Exercise branch outcome: Malformed JSON file is rejected unchanged.
    def test_bt17_121_corrupt_json(self):
        self.invalid_load(b'{"projects":')

    # BT17-122: Exercise branch outcome: Duplicate keys at any object level are rejected.
    def test_bt17_122_duplicate_json(self):
        self.invalid_load(b'{"projects":[],"tasks":[],"team_members":[],"extra":{"x":1,"x":2}}')

    # BT17-123: Exercise branch outcome: Non UTF-8 input is rejected.
    def test_bt17_123_bad_encoding(self):
        self.invalid_load(b"\xff\xfe")

    # BT17-124: Exercise branch outcome: Valid JSON syntax with invalid data structure is rejected.
    def test_bt17_124_invalid_loaded_data(self):
        self.invalid_load(b'{"projects":[],"tasks":[]}')

    # BT17-125: False branch of all optional collection guards.
    def test_bt17_125_no_optional(self):
        self.valid(data(False))

    # BT17-126: Zero iterations for optional collections.
    def test_bt17_126_empty_optional(self):
        d=empty(); d.update(users=[],milestones=[],backlog=[],acceptance_criteria={},bookmarks=[],history=[])
        self.valid(d)

    # BT17-127: Archived project may contain completed tasks.
    def test_bt17_127_archived_completed(self):
        d=data(); d["projects"][0]["status"]="Archived"
        for t in d["tasks"][:2]: t.update(status="Completed",assigned_member=1)
        self.valid(d)

    # BT17-128: Task name uniqueness scoped to each project.
    def test_bt17_128_same_name_different_project(self):
        d=data(); d["tasks"][2]["name"]=d["tasks"][0]["name"]
        self.valid(d)

    # BT17-129: Exercise dictionary target clear/update branch.
    def test_bt17_129_dict_restore(self):
        d=data(); targets=self.targets(); targets["acceptance_criteria"]={}
        self.restored(d,targets)

if __name__ == "__main__":
    unittest.main()
