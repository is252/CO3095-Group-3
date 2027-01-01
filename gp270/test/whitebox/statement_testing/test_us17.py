import json
import unittest
from copy import deepcopy
from pathlib import Path
from unittest.mock import patch
from source.data_manager import DataManager
from gp270.test.us17_helpers import (PersistenceAssertions, account, project, task, member, milestone, data, empty, changed, deleted, uk_data)


class TestUS17ST(PersistenceAssertions, unittest.TestCase):
    # ST17-01: Execute validation or I/O statement: Valid data with only the three core collections.
    def test_st17_01_valid_core(self):
        self.roundtrip(data(False))

    # ST17-02: Execute validation or I/O statement: Valid data with known optional collections.
    def test_st17_02_valid_full(self):
        self.roundtrip(data())

    # ST17-03: Execute validation or I/O statement: Valid empty dataset.
    def test_st17_03_empty(self):
        self.roundtrip(empty())

    # ST17-04: Execute validation or I/O statement: Preserve JSON-compatible future collections and Unicode text (new bug and budget shapes).
    def test_st17_04_preserve_unknown(self):
        d = data()
        d["bugs"] = [{"bug_id":1,"title":"Défaut","description":"Issue","project_id":1,"severity":"High"}]
        d["budgets"] = [{"project_id":1,"allocated_budget":100,"expenditure":10}]
        d["test_results"] = [{"result_id":1,"task_id":1,"test_id":"EP05-01","outcome":"Passed"}]
        d["future"] = {"values":[None, True, 7, "日本語"]}
        self.roundtrip(d)

    # ST17-05: Execute validation or I/O statement: Reject non-dictionary root.
    def test_st17_05_non_dict(self):
        self.invalid([], "Project data must be a dictionary.")

    # ST17-06: Execute validation or I/O statement: Missing core collection projects.
    def test_st17_06_missing_projects(self):
        self.invalid(deleted(('projects',)), 'projects must be a list.')

    # ST17-07: Execute validation or I/O statement: Reject ('projects',) = {}.
    def test_st17_07_wrong_projects(self):
        self.invalid(changed(('projects',), {}), 'projects must be a list.')

    # ST17-08: Execute validation or I/O statement: Missing core collection tasks.
    def test_st17_08_missing_tasks(self):
        self.invalid(deleted(('tasks',)), 'tasks must be a list.')

    # ST17-09: Execute validation or I/O statement: Reject ('tasks',) = {}.
    def test_st17_09_wrong_tasks(self):
        self.invalid(changed(('tasks',), {}), 'tasks must be a list.')

    # ST17-10: Execute validation or I/O statement: Missing core collection team_members.
    def test_st17_10_missing_team_members(self):
        self.invalid(deleted(('team_members',)), 'team_members must be a list.')

    # ST17-11: Execute validation or I/O statement: Reject ('team_members',) = {}.
    def test_st17_11_wrong_team_members(self):
        self.invalid(changed(('team_members',), {}), 'team_members must be a list.')

    # ST17-12: Execute validation or I/O statement: Unsupported object cannot be saved.
    def test_st17_12_non_json(self):
        d=data(); d["future"]={1,2}
        self.invalid(d, "Data must contain valid JSON values.")

    # ST17-13: Execute validation or I/O statement: Tuple and non-string keys would change value on JSON conversion.
    def test_st17_13_lossy_json(self):
        for value in ((1,2), {1:"x"}):
            with self.subTest(value=value):
                d=data(); d["future"]=value
                self.invalid(d, "Data must contain valid JSON values.")

    # ST17-14: Execute validation or I/O statement: Reject nonfinite numbers including nested values.
    def test_st17_14_nonfinite(self):
        for value in (float("nan"),float("inf"),float("-inf")):
            with self.subTest(value=value):
                self.invalid(changed(("projects",0,"budget"),value), "Data must contain valid JSON values.")

    # ST17-15: Execute validation or I/O statement: Reject a cyclic Python container rather than looping.
    def test_st17_15_recursive(self):
        d=data(); d["extra"]=d
        self.invalid(d, "Data must contain valid JSON values.")

    # ST17-16: Execute validation or I/O statement: Reject plaintext password fields anywhere, case insensitive.
    def test_st17_16_plaintext(self):
        d=data(); d["future"]=[{"nested":{"PASSWORD":"example"}}]
        self.invalid(d, "Plaintext password fields must not be saved.")

    # ST17-17: Execute validation or I/O statement: Reject ('projects', 0) = 0.
    def test_st17_17_record_not_dict(self):
        self.invalid(changed(('projects', 0), 0), 'Invalid record in projects.')

    # ST17-18: Execute validation or I/O statement: Missing required field.
    def test_st17_18_missing_field(self):
        self.invalid(deleted(("tasks",0,"description")), "Missing description in tasks.")

    # ST17-19: Execute validation or I/O statement: Reject ('projects', 0, 'project_id') = True.
    def test_st17_19_bool_id(self):
        self.invalid(changed(('projects', 0, 'project_id'), True), 'Invalid project_id in projects.')

    # ST17-20: Execute validation or I/O statement: Reject ('projects', 0, 'project_id') = 0.
    def test_st17_20_negative_id(self):
        self.invalid(changed(('projects', 0, 'project_id'), 0), 'Invalid ID in projects.')

    # ST17-21: Execute validation or I/O statement: Reject ('projects', 1, 'project_id') = 1.
    def test_st17_21_duplicate_id(self):
        self.invalid(changed(('projects', 1, 'project_id'), 1), 'Duplicate ID in projects.')

    # ST17-22: Execute validation or I/O statement: Reject ('projects', 0, 'name') = 'ab'.
    def test_st17_22_short_project_name(self):
        self.invalid(changed(('projects', 0, 'name'), 'ab'), 'Invalid length for project name.')

    # ST17-23: Execute validation or I/O statement: Reject ('projects', 0, 'name') = '@project'.
    def test_st17_23_project_bad_start(self):
        self.invalid(changed(('projects', 0, 'name'), '@project'), 'Project name must begin with a letter or number.')

    # ST17-24: Execute validation or I/O statement: Reject ('projects', 1, 'name') = ' first PROJECT '.
    def test_st17_24_duplicate_project_name(self):
        self.invalid(changed(('projects', 1, 'name'), ' first PROJECT '), 'Duplicate project name.')

    # ST17-25: Execute validation or I/O statement: Reject ('projects', 0, 'budget') = -1.
    def test_st17_25_budget_negative(self):
        self.invalid(changed(('projects', 0, 'budget'), -1), 'Project budget must be between 0 and 1000000.')

    # ST17-26: Execute validation or I/O statement: Reject ('projects', 0, 'budget') = 1000001.
    def test_st17_26_budget_large(self):
        self.invalid(changed(('projects', 0, 'budget'), 1000001), 'Project budget must be between 0 and 1000000.')

    # ST17-27: Execute validation or I/O statement: Reject ('projects', 0, 'priority') = 'Urgent'.
    def test_st17_27_project_priority(self):
        self.invalid(changed(('projects', 0, 'priority'), 'Urgent'), 'Invalid project priority.')

    # ST17-28: Execute validation or I/O statement: Reject ('projects', 0, 'status') = 'Paused'.
    def test_st17_28_project_status(self):
        self.invalid(changed(('projects', 0, 'status'), 'Paused'), 'Invalid project status.')

    # ST17-29: Execute validation or I/O statement: Reject ('projects', 0, 'start_date') = '2026-13-01'.
    def test_st17_29_invalid_date(self):
        self.invalid(changed(('projects', 0, 'start_date'), '2026-13-01'), 'Invalid date: expected %Y-%m-%d.')

    # ST17-30: Execute validation or I/O statement: Reject ('projects', 0, 'start_date') = '2026-12-1'.
    def test_st17_30_noncanonical_date(self):
        self.invalid(changed(('projects', 0, 'start_date'), '2026-12-1'), 'Invalid date: expected %Y-%m-%d.')

    # ST17-31: Execute validation or I/O statement: Reject ('projects', 0, 'end_date') = '2026-11-30'.
    def test_st17_31_reversed_date(self):
        self.invalid(changed(('projects', 0, 'end_date'), '2026-11-30'), 'Project end date precedes its start date.')

    # ST17-32: Execute validation or I/O statement: Explicit UK date configuration matches Reda’s revised format.
    def test_st17_32_uk_date(self):
        self.dm=DataManager(self.path,date_format="%d/%m/%Y")
        self.roundtrip(uk_data())

    # ST17-33: Execute validation or I/O statement: Reject date format outside supported choices.
    def test_st17_33_unsupported_format(self):
        with self.assertRaisesRegex(ValueError,"Unsupported date format"):
            DataManager(self.path,date_format="%m/%d/%Y")

    # ST17-34: Execute validation or I/O statement: Reject ('team_members', 0, 'username') = '  '.
    def test_st17_34_member_username(self):
        self.invalid(changed(('team_members', 0, 'username'), '  '), 'Invalid length for member username.')

    # ST17-35: Execute validation or I/O statement: Reject ('team_members', 0, 'role') = ''.
    def test_st17_35_member_role(self):
        self.invalid(changed(('team_members', 0, 'role'), ''), 'Invalid length for member role.')

    # ST17-36: Execute validation or I/O statement: Reject ('team_members', 1, 'username') = 'ALICE'.
    def test_st17_36_member_duplicate(self):
        self.invalid(changed(('team_members', 1, 'username'), 'ALICE'), 'Duplicate team member username.')

    # ST17-37: Execute validation or I/O statement: Reject ('team_members', 0, 'available_hours') = -1.
    def test_st17_37_member_negative_hours(self):
        self.invalid(changed(('team_members', 0, 'available_hours'), -1), 'Available hours cannot be negative.')

    # ST17-38: Execute validation or I/O statement: Reject ('team_members', 0, 'available') = False.
    def test_st17_38_member_inconsistent(self):
        self.invalid(changed(('team_members', 0, 'available'), False), 'Inconsistent member availability.')

    # ST17-39: Execute validation or I/O statement: Reject ('team_members', 0, 'skills') = [12].
    def test_st17_39_member_skill_type(self):
        self.invalid(changed(('team_members', 0, 'skills'), [12]), 'team member skill must be text.')

    # ST17-40: Execute validation or I/O statement: Reject ('team_members', 0, 'skills') = ['Python', ' Python '].
    def test_st17_40_member_duplicate_skill(self):
        self.invalid(changed(('team_members', 0, 'skills'), ['Python', ' Python ']), 'Duplicate team member skill.')

    # ST17-41: Execute validation or I/O statement: Reject ('team_members', 0, 'project_ids') = [True].
    def test_st17_41_member_invalid_project(self):
        self.invalid(changed(('team_members', 0, 'project_ids'), [True]), 'Invalid ID in member project IDs.')

    # ST17-42: Execute validation or I/O statement: Reject ('team_members', 0, 'project_ids') = [99].
    def test_st17_42_member_unknown_project(self):
        self.invalid(changed(('team_members', 0, 'project_ids'), [99]), 'Unknown ID in member project IDs.')

    # ST17-43: Execute validation or I/O statement: Reject ('team_members', 0, 'project_ids') = [1, 1].
    def test_st17_43_member_duplicate_project(self):
        self.invalid(changed(('team_members', 0, 'project_ids'), [1, 1]), 'Duplicate ID in member project IDs.')

    # ST17-44: Execute validation or I/O statement: Regression: US01/US05 lower() accepts Straße and Strasse as distinct accounts and members.
    def test_st17_44_unicode_identity(self):
        d=data(); d["users"]=[account("Straße","a@example.com"),account("Strasse","b@example.com")]
        d["team_members"][0]["username"]="Straße"; d["team_members"][1]["username"]="Strasse"
        self.roundtrip(d)

    # ST17-45: Execute validation or I/O statement: Integration regression: when users are included, a member must refer to a registered user.
    def test_st17_45_unknown_account(self):
        d=data(); d["team_members"][0]["username"]="Unregistered"
        self.invalid(d, "Team member references an unknown user account.")

    # ST17-46: Execute validation or I/O statement: Reject ('tasks', 0, 'project_id') = 99.
    def test_st17_46_task_project(self):
        self.invalid(changed(('tasks', 0, 'project_id'), 99), 'Task references an unknown project.')

    # ST17-47: Execute validation or I/O statement: Reject ('tasks', 0, 'name') = 'ab'.
    def test_st17_47_task_name(self):
        self.invalid(changed(('tasks', 0, 'name'), 'ab'), 'Invalid length for task name.')

    # ST17-48: Execute validation or I/O statement: Reject ('tasks', 0, 'description') = ''.
    def test_st17_48_task_desc(self):
        self.invalid(changed(('tasks', 0, 'description'), ''), 'Invalid length for task description.')

    # ST17-49: Execute validation or I/O statement: Reject ('tasks', 1, 'name') = 'task 1'.
    def test_st17_49_task_duplicate_name(self):
        self.invalid(changed(('tasks', 1, 'name'), 'task 1'), 'Duplicate task name within the project.')

    # ST17-50: Execute validation or I/O statement: Reject ('tasks', 0, 'priority') = 'Urgent'.
    def test_st17_50_task_priority(self):
        self.invalid(changed(('tasks', 0, 'priority'), 'Urgent'), 'Invalid task priority.')

    # ST17-51: Execute validation or I/O statement: Reject ('tasks', 0, 'status') = 'Paused'.
    def test_st17_51_task_status(self):
        self.invalid(changed(('tasks', 0, 'status'), 'Paused'), 'Invalid task status.')

    # ST17-52: Execute validation or I/O statement: Reject ('projects', 0, 'status') = 'Archived'.
    def test_st17_52_archived_unfinished(self):
        self.invalid(changed(('projects', 0, 'status'), 'Archived'), 'Archived project contains an unfinished task.')

    # ST17-53: Execute validation or I/O statement: Reject ('tasks', 0, 'estimated_hours') = 0.
    def test_st17_53_task_zero_hours(self):
        self.invalid(changed(('tasks', 0, 'estimated_hours'), 0), 'Task hours must be greater than 0 and at most 1000.')

    # ST17-54: Execute validation or I/O statement: Reject ('tasks', 0, 'estimated_hours') = 1001.
    def test_st17_54_task_hours_large(self):
        self.invalid(changed(('tasks', 0, 'estimated_hours'), 1001), 'Task hours must be greater than 0 and at most 1000.')

    # ST17-55: Execute validation or I/O statement: Reject ('tasks', 0, 'deadline') = '2026-11-30'.
    def test_st17_55_task_deadline_before(self):
        self.invalid(changed(('tasks', 0, 'deadline'), '2026-11-30'), 'Task deadline is outside the project.')

    # ST17-56: Execute validation or I/O statement: Reject ('tasks', 0, 'deadline') = '2027-01-01'.
    def test_st17_56_task_deadline_after(self):
        self.invalid(changed(('tasks', 0, 'deadline'), '2027-01-01'), 'Task deadline is outside the project.')

    # ST17-57: Execute validation or I/O statement: Reject ('tasks', 0, 'required_skills') = ['  '].
    def test_st17_57_task_skill(self):
        self.invalid(changed(('tasks', 0, 'required_skills'), ['  ']), 'Invalid length for required skill.')

    # ST17-58: Execute validation or I/O statement: Reject ('tasks', 0, 'assigned_member') = 99.
    def test_st17_58_assigned_unknown(self):
        self.invalid(changed(('tasks', 0, 'assigned_member'), 99), 'Task references an unknown team member.')

    # ST17-59: Execute validation or I/O statement: Reject ('tasks', 2, 'assigned_member') = 2.
    def test_st17_59_assigned_not_in_project(self):
        self.invalid(changed(('tasks', 2, 'assigned_member'), 2), 'Assigned member does not belong to the project.')

    # ST17-60: Execute validation or I/O statement: Reject ('tasks', 0, 'status') = 'Completed'.
    def test_st17_60_completed_unassigned(self):
        self.invalid(changed(('tasks', 0, 'status'), 'Completed'), 'Completed task has no assigned member.')

    # ST17-61: Execute validation or I/O statement: Completed task with an assigned member and no unfinished dependencies.
    def test_st17_61_assigned_complete(self):
        d=data(); d["tasks"][0].update(status="Completed",assigned_member=1)
        self.roundtrip(d)

    # ST17-62: Execute validation or I/O statement: Reject ('tasks', 0, 'dependencies') = [99].
    def test_st17_62_unknown_dependency(self):
        self.invalid(changed(('tasks', 0, 'dependencies'), [99]), 'Unknown ID in task dependencies.')

    # ST17-63: Execute validation or I/O statement: Reject ('tasks', 0, 'dependencies') = [0].
    def test_st17_63_bad_dependency(self):
        self.invalid(changed(('tasks', 0, 'dependencies'), [0]), 'Invalid ID in task dependencies.')

    # ST17-64: Execute validation or I/O statement: Reject ('tasks', 1, 'dependencies') = [1, 1].
    def test_st17_64_duplicate_dependency(self):
        self.invalid(changed(('tasks', 1, 'dependencies'), [1, 1]), 'Duplicate ID in task dependencies.')

    # ST17-65: Execute validation or I/O statement: Reject ('tasks', 0, 'dependencies') = [3].
    def test_st17_65_cross_dependency(self):
        self.invalid(changed(('tasks', 0, 'dependencies'), [3]), 'Cross-project dependency detected.')

    # ST17-66: Execute validation or I/O statement: Reject ('tasks', 0, 'dependencies') = [1].
    def test_st17_66_self_cycle(self):
        self.invalid(changed(('tasks', 0, 'dependencies'), [1]), 'Circular task dependency detected.')

    # ST17-67: Execute validation or I/O statement: Reject ('tasks', 0, 'dependencies') = [2].
    def test_st17_67_mutual_cycle(self):
        self.invalid(changed(('tasks', 0, 'dependencies'), [2]), 'Circular task dependency detected.')

    # ST17-68: Execute validation or I/O statement: Integration regression: US09 disallows starting a task with unfinished dependencies.
    def test_st17_68_started_unfinished(self):
        d=data(); d["tasks"][1]["status"]="In Progress"
        self.invalid(d, "Started task has an unfinished dependency.")

    # ST17-69: Execute validation or I/O statement: Integration regression: US09 disallows completing a task with unfinished dependencies.
    def test_st17_69_completed_unfinished(self):
        d=data(); d["tasks"][1].update(status="Completed",assigned_member=1)
        self.invalid(d, "Started task has an unfinished dependency.")

    # ST17-70: Execute validation or I/O statement: A started task whose dependency is completed is valid.
    def test_st17_70_started_finished_dependency(self):
        d=data(); d["tasks"][0].update(status="Completed",assigned_member=1); d["tasks"][1]["status"]="In Progress"
        self.valid(d)

    # ST17-71: Execute validation or I/O statement: Reject ('tasks', 0, 'subtasks') = {}.
    def test_st17_71_wrong_subtasks(self):
        self.invalid(changed(('tasks', 0, 'subtasks'), {}), 'subtasks must be a list.')

    # ST17-72: Execute validation or I/O statement: Reject ('tasks', 0, 'subtasks', 0, 'parent_task_id') = 2.
    def test_st17_72_subtask_parent(self):
        self.invalid(changed(('tasks', 0, 'subtasks', 0, 'parent_task_id'), 2), 'Invalid subtask parent.')

    # ST17-73: Execute validation or I/O statement: Reject ('tasks', 0, 'subtasks', 0, 'name') = 'ab'.
    def test_st17_73_subtask_name(self):
        self.invalid(changed(('tasks', 0, 'subtasks', 0, 'name'), 'ab'), 'Invalid length for subtask name.')

    # ST17-74: Execute validation or I/O statement: Reject ('tasks', 0, 'subtasks', 0, 'status') = 'Unknown'.
    def test_st17_74_subtask_status(self):
        self.invalid(changed(('tasks', 0, 'subtasks', 0, 'status'), 'Unknown'), 'Invalid subtask status.')

    # ST17-75: Execute validation or I/O statement: Reject ('users',) = {}.
    def test_st17_75_users_type(self):
        self.invalid(changed(('users',), {}), 'Users must be a list.')

    # ST17-76: Execute validation or I/O statement: Reject ('users', 0, 'username') = 'Ab'.
    def test_st17_76_username_short(self):
        self.invalid(changed(('users', 0, 'username'), 'Ab'), 'Invalid registered username.')

    # ST17-77: Execute validation or I/O statement: Reject ('users', 0, 'username') = 'A!b'.
    def test_st17_77_username_symbol(self):
        self.invalid(changed(('users', 0, 'username'), 'A!b'), 'Invalid registered username.')

    # ST17-78: Execute validation or I/O statement: Reject ('users', 0, 'email') = ' '.
    def test_st17_78_email_blank(self):
        self.invalid(changed(('users', 0, 'email'), ' '), 'Invalid registered email.')

    # ST17-79: Execute validation or I/O statement: Reject ('users', 0, 'email') = 'alice.example.com'.
    def test_st17_79_email_no_at(self):
        self.invalid(changed(('users', 0, 'email'), 'alice.example.com'), 'Invalid registered email.')

    # ST17-80: Execute validation or I/O statement: Reject ('users', 0, 'email') = 'alice@example'.
    def test_st17_80_email_no_dot(self):
        self.invalid(changed(('users', 0, 'email'), 'alice@example'), 'Invalid registered email.')

    # ST17-81: Execute validation or I/O statement: Reject ('users', 1, 'username') = 'ALICE'.
    def test_st17_81_duplicate_username(self):
        self.invalid(changed(('users', 1, 'username'), 'ALICE'), 'Duplicate registered username or email.')

    # ST17-82: Execute validation or I/O statement: Reject ('users', 1, 'email') = 'ALICE@EXAMPLE.COM'.
    def test_st17_82_duplicate_email(self):
        self.invalid(changed(('users', 1, 'email'), 'ALICE@EXAMPLE.COM'), 'Duplicate registered username or email.')

    # ST17-83: Execute validation or I/O statement: Reject ('users', 0, 'salt') = 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'.
    def test_st17_83_short_salt(self):
        self.invalid(changed(('users', 0, 'salt'), 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'), 'Invalid password salt.')

    # ST17-84: Execute validation or I/O statement: Reject ('users', 0, 'salt') = 'zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz'.
    def test_st17_84_nonhex_salt(self):
        self.invalid(changed(('users', 0, 'salt'), 'zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz'), 'Invalid password salt.')

    # ST17-85: Execute validation or I/O statement: Reject ('users', 0, 'password_hash') = 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'.
    def test_st17_85_short_hash(self):
        self.invalid(changed(('users', 0, 'password_hash'), 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'), 'Invalid password hash.')

    # ST17-86: Execute validation or I/O statement: Reject ('users', 0, 'password_hash') = 'zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz'.
    def test_st17_86_nonhex_hash(self):
        self.invalid(changed(('users', 0, 'password_hash'), 'zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz'), 'Invalid password hash.')

    # ST17-87: Execute validation or I/O statement: Reject ('backlog', 0, 'type') = 'Task'.
    def test_st17_87_backlog_type(self):
        self.invalid(changed(('backlog', 0, 'type'), 'Task'), 'Invalid backlog item type.')

    # ST17-88: Execute validation or I/O statement: Reject ('backlog', 0, 'title') = ''.
    def test_st17_88_backlog_title(self):
        self.invalid(changed(('backlog', 0, 'title'), ''), 'Invalid length for backlog title.')

    # ST17-89: Execute validation or I/O statement: Reject ('backlog', 0, 'description') = ''.
    def test_st17_89_backlog_description(self):
        self.invalid(changed(('backlog', 0, 'description'), ''), 'Invalid length for backlog description.')

    # ST17-90: Execute validation or I/O statement: Reject ('backlog', 0, 'priority') = False.
    def test_st17_90_backlog_priority_wrong(self):
        self.invalid(changed(('backlog', 0, 'priority'), False), 'Invalid backlog priority.')

    # ST17-91: Execute validation or I/O statement: Reject ('backlog', 0, 'priority') = 4.
    def test_st17_91_backlog_priority_range(self):
        self.invalid(changed(('backlog', 0, 'priority'), 4), 'Invalid backlog priority.')

    # ST17-92: Execute validation or I/O statement: Priority optional for backlog items.
    def test_st17_92_backlog_without_priority(self):
        self.valid(deleted(("backlog",0,"priority")))

    # ST17-93: Execute validation or I/O statement: Reject ('acceptance_criteria',) = [].
    def test_st17_93_criteria_non_dict(self):
        self.invalid(changed(('acceptance_criteria',), []), 'Acceptance criteria must be a dictionary.')

    # ST17-94: Execute validation or I/O statement: Reject ('acceptance_criteria', 'US05') = 'text'.
    def test_st17_94_criteria_not_list(self):
        self.invalid(changed(('acceptance_criteria', 'US05'), 'text'), 'Acceptance criteria must be lists.')

    # ST17-95: Execute validation or I/O statement: Reject ('acceptance_criteria', 'US05') = [''].
    def test_st17_95_criteria_blank(self):
        self.invalid(changed(('acceptance_criteria', 'US05'), ['']), 'Invalid length for acceptance criterion.')

    # ST17-96: Execute validation or I/O statement: Reject ('acceptance_criteria',) = {' ': ['Something']}.
    def test_st17_96_criteria_id(self):
        self.invalid(changed(('acceptance_criteria',), {' ': ['Something']}), 'Invalid length for user story ID.')

    # ST17-97: Execute validation or I/O statement: Reject ('milestones', 0, 'project_id') = 99.
    def test_st17_97_milestone_project(self):
        self.invalid(changed(('milestones', 0, 'project_id'), 99), 'Milestone references an unknown project.')

    # ST17-98: Execute validation or I/O statement: Reject ('milestones', 0, 'name') = 'ab'.
    def test_st17_98_milestone_name(self):
        self.invalid(changed(('milestones', 0, 'name'), 'ab'), 'Invalid length for milestone name.')

    # ST17-99: Execute validation or I/O statement: Reject ('milestones', 0, 'description') = ''.
    def test_st17_99_milestone_desc(self):
        self.invalid(changed(('milestones', 0, 'description'), ''), 'Invalid length for milestone description.')

    # ST17-100: Execute validation or I/O statement: Duplicate milestone name in same project.
    def test_st17_100_milestone_duplicate(self):
        d=data(); d["milestones"].append(milestone(2))
        self.invalid(d,"Duplicate milestone name.")

    # ST17-101: Execute validation or I/O statement: Reject ('milestones', 0, 'target_date') = '2027-01-01'.
    def test_st17_101_milestone_date(self):
        self.invalid(changed(('milestones', 0, 'target_date'), '2027-01-01'), 'Milestone target date is outside the project.')

    # ST17-102: Execute validation or I/O statement: Reject ('milestones', 0, 'status') = 'Unknown'.
    def test_st17_102_milestone_status(self):
        self.invalid(changed(('milestones', 0, 'status'), 'Unknown'), 'Invalid milestone status.')

    # ST17-103: Execute validation or I/O statement: Reject ('bookmarks',) = {}.
    def test_st17_103_bookmarks_type(self):
        self.invalid(changed(('bookmarks',), {}), 'bookmarks must be a list.')

    # ST17-104: Execute validation or I/O statement: Reject ('history',) = {}.
    def test_st17_104_history_type(self):
        self.invalid(changed(('history',), {}), 'history must be a list.')

    # ST17-105: Execute validation or I/O statement: Snapshot is deeply independent of live lists and records.
    def test_st17_105_collect_copy(self):
        d=data(); saved=self.dm.collect_data(d)
        self.assertEqual(saved,d); self.assertIsNot(saved,d)
        saved["projects"][0]["name"]="Changed"
        self.assertEqual(d["projects"][0]["name"],"First project")

    # ST17-106: Execute validation or I/O statement: collect_data must reject invalid input.
    def test_st17_106_collect_invalid(self):
        with self.assertRaises(ValueError):
            self.dm.collect_data({})

    # ST17-107: Execute validation or I/O statement: Restore lists and dictionaries in place; no snapshot aliasing.
    def test_st17_107_restore_success(self):
        d=data(); targets=self.targets(); targets["acceptance_criteria"]={"old":[]}
        self.restored(d,targets)

    # ST17-108: Execute validation or I/O statement: Clear preexisting shared lists with empty save.
    def test_st17_108_restore_empty(self):
        self.restored(empty(),self.targets())

    # ST17-109: Execute validation or I/O statement: Invalid stored data does not modify targets.
    def test_st17_109_restore_invalid_data(self):
        self.invalid_restore({},self.targets())

    # ST17-110: Execute validation or I/O statement: Reject malformed restore targets.
    def test_st17_110_restore_not_dict(self):
        self.invalid_restore(data(),[])

    # ST17-111: Execute validation or I/O statement: Missing a core restore target.
    def test_st17_111_restore_missing_target(self):
        targets=self.targets(); del targets["tasks"]
        self.invalid_restore(data(),targets)

    # ST17-112: Execute validation or I/O statement: Requested target absent from snapshot.
    def test_st17_112_restore_missing_saved(self):
        targets=self.targets(); targets["unknown"]=[]
        self.invalid_restore(data(),targets)

    # ST17-113: Execute validation or I/O statement: Reject mismatched target type before changing any lists.
    def test_st17_113_restore_type(self):
        targets=self.targets(); targets["team_members"]={}
        self.invalid_restore(data(),targets)

    # ST17-114: Execute validation or I/O statement: Reject two target names using same list object.
    def test_st17_114_restore_alias(self):
        targets=self.targets(); targets["tasks"]=targets["projects"]
        self.invalid_restore(data(),targets)

    # ST17-115: Execute validation or I/O statement: Failed validation does not overwrite previous good file.
    def test_st17_115_invalid_save(self):
        self.invalid_save(changed(("tasks",0,"dependencies"),[99]))

    # ST17-116: Execute validation or I/O statement: Second successful save replaces old file.
    def test_st17_116_overwrite(self):
        self.dm.save_data(empty()); self.roundtrip(data())

    # ST17-117: Execute validation or I/O statement: Injected os.replace error preserves previous file and cleans temp.
    def test_st17_117_replace_failure(self):
        self.dm.save_data(empty()); before=self.path.read_bytes()
        with patch("source.data_manager.os.replace",side_effect=OSError("simulated")):
            with self.assertRaises(OSError):
                self.dm.save_data(data())
        self.assertEqual(self.path.read_bytes(),before)
        self.assertEqual(list(self.path.parent.glob("*.tmp")),[])

    # ST17-118: Execute validation or I/O statement: Injected dump error preserves original and cleans temporary file.
    def test_st17_118_write_failure(self):
        self.dm.save_data(empty()); before=self.path.read_bytes()
        with patch("source.data_manager.json.dump",side_effect=OSError("simulated")):
            with self.assertRaises(OSError):
                self.dm.save_data(data())
        self.assertEqual(self.path.read_bytes(),before)
        self.assertEqual(list(self.path.parent.glob("*.tmp")),[])

    # ST17-119: Execute validation or I/O statement: File creation failure before temporary_path is assigned.
    def test_st17_119_temp_creation_failure(self):
        with patch("source.data_manager.NamedTemporaryFile",side_effect=OSError("simulated")):
            with self.assertRaises(OSError):
                self.dm.save_data(data())
        self.assertFalse(self.path.exists())
        self.assertEqual(list(self.path.parent.glob("*.tmp")),[])

    # ST17-120: Execute validation or I/O statement: Loading a nonexistent file raises FileNotFoundError.
    def test_st17_120_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            self.dm.load_data()

    # ST17-121: Execute validation or I/O statement: Malformed JSON file is rejected unchanged.
    def test_st17_121_corrupt_json(self):
        self.invalid_load(b'{"projects":')

    # ST17-122: Execute validation or I/O statement: Duplicate keys at any object level are rejected.
    def test_st17_122_duplicate_json(self):
        self.invalid_load(b'{"projects":[],"tasks":[],"team_members":[],"extra":{"x":1,"x":2}}')

    # ST17-123: Execute validation or I/O statement: Non UTF-8 input is rejected.
    def test_st17_123_bad_encoding(self):
        self.invalid_load(b"\xff\xfe")

    # ST17-124: Execute validation or I/O statement: Valid JSON syntax with invalid data structure is rejected.
    def test_st17_124_invalid_loaded_data(self):
        self.invalid_load(b'{"projects":[],"tasks":[]}')

if __name__ == "__main__":
    unittest.main()
