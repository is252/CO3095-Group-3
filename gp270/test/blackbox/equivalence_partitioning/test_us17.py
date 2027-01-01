import json
import unittest
from copy import deepcopy
from pathlib import Path
from unittest.mock import patch
from source.data_manager import DataManager
from gp270.test.us17_helpers import (PersistenceAssertions, account, project, task, member, milestone, data, empty, changed, deleted, uk_data)


class TestUS17EP(PersistenceAssertions, unittest.TestCase):
    # EP17-01: Valid data with only the three core collections.
    def test_ep17_01_valid_core(self):
        self.roundtrip(data(False))

    # EP17-02: Valid data with known optional collections.
    def test_ep17_02_valid_full(self):
        self.roundtrip(data())

    # EP17-03: Valid empty dataset.
    def test_ep17_03_empty(self):
        self.roundtrip(empty())

    # EP17-04: Preserve JSON-compatible future collections and Unicode text (new bug and budget shapes).
    def test_ep17_04_preserve_unknown(self):
        d = data()
        d["bugs"] = [{"bug_id":1,"title":"Défaut","description":"Issue","project_id":1,"severity":"High"}]
        d["budgets"] = [{"project_id":1,"allocated_budget":100,"expenditure":10}]
        d["test_results"] = [{"result_id":1,"task_id":1,"test_id":"EP05-01","outcome":"Passed"}]
        d["future"] = {"values":[None, True, 7, "日本語"]}
        self.roundtrip(d)

    # EP17-05: Reject non-dictionary root.
    def test_ep17_05_non_dict(self):
        self.invalid([], "Project data must be a dictionary.")

    # EP17-06: Missing core collection projects.
    def test_ep17_06_missing_projects(self):
        self.invalid(deleted(('projects',)), 'projects must be a list.')

    # EP17-07: Reject ('projects',) = {}.
    def test_ep17_07_wrong_projects(self):
        self.invalid(changed(('projects',), {}), 'projects must be a list.')

    # EP17-08: Missing core collection tasks.
    def test_ep17_08_missing_tasks(self):
        self.invalid(deleted(('tasks',)), 'tasks must be a list.')

    # EP17-09: Reject ('tasks',) = {}.
    def test_ep17_09_wrong_tasks(self):
        self.invalid(changed(('tasks',), {}), 'tasks must be a list.')

    # EP17-10: Missing core collection team_members.
    def test_ep17_10_missing_team_members(self):
        self.invalid(deleted(('team_members',)), 'team_members must be a list.')

    # EP17-11: Reject ('team_members',) = {}.
    def test_ep17_11_wrong_team_members(self):
        self.invalid(changed(('team_members',), {}), 'team_members must be a list.')

    # EP17-12: Unsupported object cannot be saved.
    def test_ep17_12_non_json(self):
        d=data(); d["future"]={1,2}
        self.invalid(d, "Data must contain valid JSON values.")

    # EP17-13: Tuple and non-string keys would change value on JSON conversion.
    def test_ep17_13_lossy_json(self):
        for value in ((1,2), {1:"x"}):
            with self.subTest(value=value):
                d=data(); d["future"]=value
                self.invalid(d, "Data must contain valid JSON values.")

    # EP17-14: Reject nonfinite numbers including nested values.
    def test_ep17_14_nonfinite(self):
        for value in (float("nan"),float("inf"),float("-inf")):
            with self.subTest(value=value):
                self.invalid(changed(("projects",0,"budget"),value), "Data must contain valid JSON values.")

    # EP17-15: Reject a cyclic Python container rather than looping.
    def test_ep17_15_recursive(self):
        d=data(); d["extra"]=d
        self.invalid(d, "Data must contain valid JSON values.")

    # EP17-16: Reject plaintext password fields anywhere, case insensitive.
    def test_ep17_16_plaintext(self):
        d=data(); d["future"]=[{"nested":{"PASSWORD":"example"}}]
        self.invalid(d, "Plaintext password fields must not be saved.")

    # EP17-17: Reject ('projects', 0) = 0.
    def test_ep17_17_record_not_dict(self):
        self.invalid(changed(('projects', 0), 0), 'Invalid record in projects.')

    # EP17-18: Missing required field.
    def test_ep17_18_missing_field(self):
        self.invalid(deleted(("tasks",0,"description")), "Missing description in tasks.")

    # EP17-19: Reject ('projects', 0, 'project_id') = True.
    def test_ep17_19_bool_id(self):
        self.invalid(changed(('projects', 0, 'project_id'), True), 'Invalid project_id in projects.')

    # EP17-20: Reject ('projects', 0, 'project_id') = 0.
    def test_ep17_20_negative_id(self):
        self.invalid(changed(('projects', 0, 'project_id'), 0), 'Invalid ID in projects.')

    # EP17-21: Reject ('projects', 1, 'project_id') = 1.
    def test_ep17_21_duplicate_id(self):
        self.invalid(changed(('projects', 1, 'project_id'), 1), 'Duplicate ID in projects.')

    # EP17-22: Reject ('projects', 0, 'name') = 'ab'.
    def test_ep17_22_short_project_name(self):
        self.invalid(changed(('projects', 0, 'name'), 'ab'), 'Invalid length for project name.')

    # EP17-23: Reject ('projects', 0, 'name') = '@project'.
    def test_ep17_23_project_bad_start(self):
        self.invalid(changed(('projects', 0, 'name'), '@project'), 'Project name must begin with a letter or number.')

    # EP17-24: Reject ('projects', 1, 'name') = ' first PROJECT '.
    def test_ep17_24_duplicate_project_name(self):
        self.invalid(changed(('projects', 1, 'name'), ' first PROJECT '), 'Duplicate project name.')

    # EP17-25: Reject ('projects', 0, 'budget') = -1.
    def test_ep17_25_budget_negative(self):
        self.invalid(changed(('projects', 0, 'budget'), -1), 'Project budget must be between 0 and 1000000.')

    # EP17-26: Reject ('projects', 0, 'budget') = 1000001.
    def test_ep17_26_budget_large(self):
        self.invalid(changed(('projects', 0, 'budget'), 1000001), 'Project budget must be between 0 and 1000000.')

    # EP17-27: Reject ('projects', 0, 'priority') = 'Urgent'.
    def test_ep17_27_project_priority(self):
        self.invalid(changed(('projects', 0, 'priority'), 'Urgent'), 'Invalid project priority.')

    # EP17-28: Reject ('projects', 0, 'status') = 'Paused'.
    def test_ep17_28_project_status(self):
        self.invalid(changed(('projects', 0, 'status'), 'Paused'), 'Invalid project status.')

    # EP17-29: Reject ('projects', 0, 'start_date') = '2026-13-01'.
    def test_ep17_29_invalid_date(self):
        self.invalid(changed(('projects', 0, 'start_date'), '2026-13-01'), 'Invalid date: expected %Y-%m-%d.')

    # EP17-30: Reject ('projects', 0, 'start_date') = '2026-12-1'.
    def test_ep17_30_noncanonical_date(self):
        self.invalid(changed(('projects', 0, 'start_date'), '2026-12-1'), 'Invalid date: expected %Y-%m-%d.')

    # EP17-31: Reject ('projects', 0, 'end_date') = '2026-11-30'.
    def test_ep17_31_reversed_date(self):
        self.invalid(changed(('projects', 0, 'end_date'), '2026-11-30'), 'Project end date precedes its start date.')

    # EP17-32: Explicit UK date configuration matches Reda’s revised format.
    def test_ep17_32_uk_date(self):
        self.dm=DataManager(self.path,date_format="%d/%m/%Y")
        self.roundtrip(uk_data())

    # EP17-33: Reject date format outside supported choices.
    def test_ep17_33_unsupported_format(self):
        with self.assertRaisesRegex(ValueError,"Unsupported date format"):
            DataManager(self.path,date_format="%m/%d/%Y")

    # EP17-34: Reject ('team_members', 0, 'username') = '  '.
    def test_ep17_34_member_username(self):
        self.invalid(changed(('team_members', 0, 'username'), '  '), 'Invalid length for member username.')

    # EP17-35: Reject ('team_members', 0, 'role') = ''.
    def test_ep17_35_member_role(self):
        self.invalid(changed(('team_members', 0, 'role'), ''), 'Invalid length for member role.')

    # EP17-36: Reject ('team_members', 1, 'username') = 'ALICE'.
    def test_ep17_36_member_duplicate(self):
        self.invalid(changed(('team_members', 1, 'username'), 'ALICE'), 'Duplicate team member username.')

    # EP17-37: Reject ('team_members', 0, 'available_hours') = -1.
    def test_ep17_37_member_negative_hours(self):
        self.invalid(changed(('team_members', 0, 'available_hours'), -1), 'Available hours cannot be negative.')

    # EP17-38: Reject ('team_members', 0, 'available') = False.
    def test_ep17_38_member_inconsistent(self):
        self.invalid(changed(('team_members', 0, 'available'), False), 'Inconsistent member availability.')

    # EP17-39: Reject ('team_members', 0, 'skills') = [12].
    def test_ep17_39_member_skill_type(self):
        self.invalid(changed(('team_members', 0, 'skills'), [12]), 'team member skill must be text.')

    # EP17-40: Reject ('team_members', 0, 'skills') = ['Python', ' Python '].
    def test_ep17_40_member_duplicate_skill(self):
        self.invalid(changed(('team_members', 0, 'skills'), ['Python', ' Python ']), 'Duplicate team member skill.')

    # EP17-41: Reject ('team_members', 0, 'project_ids') = [True].
    def test_ep17_41_member_invalid_project(self):
        self.invalid(changed(('team_members', 0, 'project_ids'), [True]), 'Invalid ID in member project IDs.')

    # EP17-42: Reject ('team_members', 0, 'project_ids') = [99].
    def test_ep17_42_member_unknown_project(self):
        self.invalid(changed(('team_members', 0, 'project_ids'), [99]), 'Unknown ID in member project IDs.')

    # EP17-43: Reject ('team_members', 0, 'project_ids') = [1, 1].
    def test_ep17_43_member_duplicate_project(self):
        self.invalid(changed(('team_members', 0, 'project_ids'), [1, 1]), 'Duplicate ID in member project IDs.')

    # EP17-44: Regression: US01/US05 lower() accepts Straße and Strasse as distinct accounts and members.
    def test_ep17_44_unicode_identity(self):
        d=data(); d["users"]=[account("Straße","a@example.com"),account("Strasse","b@example.com")]
        d["team_members"][0]["username"]="Straße"; d["team_members"][1]["username"]="Strasse"
        self.roundtrip(d)

    # EP17-45: Integration regression: when users are included, a member must refer to a registered user.
    def test_ep17_45_unknown_account(self):
        d=data(); d["team_members"][0]["username"]="Unregistered"
        self.invalid(d, "Team member references an unknown user account.")

    # EP17-46: Reject ('tasks', 0, 'project_id') = 99.
    def test_ep17_46_task_project(self):
        self.invalid(changed(('tasks', 0, 'project_id'), 99), 'Task references an unknown project.')

    # EP17-47: Reject ('tasks', 0, 'name') = 'ab'.
    def test_ep17_47_task_name(self):
        self.invalid(changed(('tasks', 0, 'name'), 'ab'), 'Invalid length for task name.')

    # EP17-48: Reject ('tasks', 0, 'description') = ''.
    def test_ep17_48_task_desc(self):
        self.invalid(changed(('tasks', 0, 'description'), ''), 'Invalid length for task description.')

    # EP17-49: Reject ('tasks', 1, 'name') = 'task 1'.
    def test_ep17_49_task_duplicate_name(self):
        self.invalid(changed(('tasks', 1, 'name'), 'task 1'), 'Duplicate task name within the project.')

    # EP17-50: Reject ('tasks', 0, 'priority') = 'Urgent'.
    def test_ep17_50_task_priority(self):
        self.invalid(changed(('tasks', 0, 'priority'), 'Urgent'), 'Invalid task priority.')

    # EP17-51: Reject ('tasks', 0, 'status') = 'Paused'.
    def test_ep17_51_task_status(self):
        self.invalid(changed(('tasks', 0, 'status'), 'Paused'), 'Invalid task status.')

    # EP17-52: Reject ('projects', 0, 'status') = 'Archived'.
    def test_ep17_52_archived_unfinished(self):
        self.invalid(changed(('projects', 0, 'status'), 'Archived'), 'Archived project contains an unfinished task.')

    # EP17-53: Reject ('tasks', 0, 'estimated_hours') = 0.
    def test_ep17_53_task_zero_hours(self):
        self.invalid(changed(('tasks', 0, 'estimated_hours'), 0), 'Task hours must be greater than 0 and at most 1000.')

    # EP17-54: Reject ('tasks', 0, 'estimated_hours') = 1001.
    def test_ep17_54_task_hours_large(self):
        self.invalid(changed(('tasks', 0, 'estimated_hours'), 1001), 'Task hours must be greater than 0 and at most 1000.')

    # EP17-55: Reject ('tasks', 0, 'deadline') = '2026-11-30'.
    def test_ep17_55_task_deadline_before(self):
        self.invalid(changed(('tasks', 0, 'deadline'), '2026-11-30'), 'Task deadline is outside the project.')

    # EP17-56: Reject ('tasks', 0, 'deadline') = '2027-01-01'.
    def test_ep17_56_task_deadline_after(self):
        self.invalid(changed(('tasks', 0, 'deadline'), '2027-01-01'), 'Task deadline is outside the project.')

    # EP17-57: Reject ('tasks', 0, 'required_skills') = ['  '].
    def test_ep17_57_task_skill(self):
        self.invalid(changed(('tasks', 0, 'required_skills'), ['  ']), 'Invalid length for required skill.')

    # EP17-58: Reject ('tasks', 0, 'assigned_member') = 99.
    def test_ep17_58_assigned_unknown(self):
        self.invalid(changed(('tasks', 0, 'assigned_member'), 99), 'Task references an unknown team member.')

    # EP17-59: Reject ('tasks', 2, 'assigned_member') = 2.
    def test_ep17_59_assigned_not_in_project(self):
        self.invalid(changed(('tasks', 2, 'assigned_member'), 2), 'Assigned member does not belong to the project.')

    # EP17-60: Reject ('tasks', 0, 'status') = 'Completed'.
    def test_ep17_60_completed_unassigned(self):
        self.invalid(changed(('tasks', 0, 'status'), 'Completed'), 'Completed task has no assigned member.')

    # EP17-61: Completed task with an assigned member and no unfinished dependencies.
    def test_ep17_61_assigned_complete(self):
        d=data(); d["tasks"][0].update(status="Completed",assigned_member=1)
        self.roundtrip(d)

    # EP17-62: Reject ('tasks', 0, 'dependencies') = [99].
    def test_ep17_62_unknown_dependency(self):
        self.invalid(changed(('tasks', 0, 'dependencies'), [99]), 'Unknown ID in task dependencies.')

    # EP17-63: Reject ('tasks', 0, 'dependencies') = [0].
    def test_ep17_63_bad_dependency(self):
        self.invalid(changed(('tasks', 0, 'dependencies'), [0]), 'Invalid ID in task dependencies.')

    # EP17-64: Reject ('tasks', 1, 'dependencies') = [1, 1].
    def test_ep17_64_duplicate_dependency(self):
        self.invalid(changed(('tasks', 1, 'dependencies'), [1, 1]), 'Duplicate ID in task dependencies.')

    # EP17-65: Reject ('tasks', 0, 'dependencies') = [3].
    def test_ep17_65_cross_dependency(self):
        self.invalid(changed(('tasks', 0, 'dependencies'), [3]), 'Cross-project dependency detected.')

    # EP17-66: Reject ('tasks', 0, 'dependencies') = [1].
    def test_ep17_66_self_cycle(self):
        self.invalid(changed(('tasks', 0, 'dependencies'), [1]), 'Circular task dependency detected.')

    # EP17-67: Reject ('tasks', 0, 'dependencies') = [2].
    def test_ep17_67_mutual_cycle(self):
        self.invalid(changed(('tasks', 0, 'dependencies'), [2]), 'Circular task dependency detected.')

    # EP17-68: Integration regression: US09 disallows starting a task with unfinished dependencies.
    def test_ep17_68_started_unfinished(self):
        d=data(); d["tasks"][1]["status"]="In Progress"
        self.invalid(d, "Started task has an unfinished dependency.")

    # EP17-69: Integration regression: US09 disallows completing a task with unfinished dependencies.
    def test_ep17_69_completed_unfinished(self):
        d=data(); d["tasks"][1].update(status="Completed",assigned_member=1)
        self.invalid(d, "Started task has an unfinished dependency.")

    # EP17-70: A started task whose dependency is completed is valid.
    def test_ep17_70_started_finished_dependency(self):
        d=data(); d["tasks"][0].update(status="Completed",assigned_member=1); d["tasks"][1]["status"]="In Progress"
        self.valid(d)

    # EP17-71: Reject ('tasks', 0, 'subtasks') = {}.
    def test_ep17_71_wrong_subtasks(self):
        self.invalid(changed(('tasks', 0, 'subtasks'), {}), 'subtasks must be a list.')

    # EP17-72: Reject ('tasks', 0, 'subtasks', 0, 'parent_task_id') = 2.
    def test_ep17_72_subtask_parent(self):
        self.invalid(changed(('tasks', 0, 'subtasks', 0, 'parent_task_id'), 2), 'Invalid subtask parent.')

    # EP17-73: Reject ('tasks', 0, 'subtasks', 0, 'name') = 'ab'.
    def test_ep17_73_subtask_name(self):
        self.invalid(changed(('tasks', 0, 'subtasks', 0, 'name'), 'ab'), 'Invalid length for subtask name.')

    # EP17-74: Reject ('tasks', 0, 'subtasks', 0, 'status') = 'Unknown'.
    def test_ep17_74_subtask_status(self):
        self.invalid(changed(('tasks', 0, 'subtasks', 0, 'status'), 'Unknown'), 'Invalid subtask status.')

    # EP17-75: Reject ('users',) = {}.
    def test_ep17_75_users_type(self):
        self.invalid(changed(('users',), {}), 'Users must be a list.')

    # EP17-76: Reject ('users', 0, 'username') = 'Ab'.
    def test_ep17_76_username_short(self):
        self.invalid(changed(('users', 0, 'username'), 'Ab'), 'Invalid registered username.')

    # EP17-77: Reject ('users', 0, 'username') = 'A!b'.
    def test_ep17_77_username_symbol(self):
        self.invalid(changed(('users', 0, 'username'), 'A!b'), 'Invalid registered username.')

    # EP17-78: Reject ('users', 0, 'email') = ' '.
    def test_ep17_78_email_blank(self):
        self.invalid(changed(('users', 0, 'email'), ' '), 'Invalid registered email.')

    # EP17-79: Reject ('users', 0, 'email') = 'alice.example.com'.
    def test_ep17_79_email_no_at(self):
        self.invalid(changed(('users', 0, 'email'), 'alice.example.com'), 'Invalid registered email.')

    # EP17-80: Reject ('users', 0, 'email') = 'alice@example'.
    def test_ep17_80_email_no_dot(self):
        self.invalid(changed(('users', 0, 'email'), 'alice@example'), 'Invalid registered email.')

    # EP17-81: Reject ('users', 1, 'username') = 'ALICE'.
    def test_ep17_81_duplicate_username(self):
        self.invalid(changed(('users', 1, 'username'), 'ALICE'), 'Duplicate registered username or email.')

    # EP17-82: Reject ('users', 1, 'email') = 'ALICE@EXAMPLE.COM'.
    def test_ep17_82_duplicate_email(self):
        self.invalid(changed(('users', 1, 'email'), 'ALICE@EXAMPLE.COM'), 'Duplicate registered username or email.')

    # EP17-83: Reject ('users', 0, 'salt') = 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'.
    def test_ep17_83_short_salt(self):
        self.invalid(changed(('users', 0, 'salt'), 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'), 'Invalid password salt.')

    # EP17-84: Reject ('users', 0, 'salt') = 'zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz'.
    def test_ep17_84_nonhex_salt(self):
        self.invalid(changed(('users', 0, 'salt'), 'zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz'), 'Invalid password salt.')

    # EP17-85: Reject ('users', 0, 'password_hash') = 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'.
    def test_ep17_85_short_hash(self):
        self.invalid(changed(('users', 0, 'password_hash'), 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'), 'Invalid password hash.')

    # EP17-86: Reject ('users', 0, 'password_hash') = 'zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz'.
    def test_ep17_86_nonhex_hash(self):
        self.invalid(changed(('users', 0, 'password_hash'), 'zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz'), 'Invalid password hash.')

    # EP17-87: Reject ('backlog', 0, 'type') = 'Task'.
    def test_ep17_87_backlog_type(self):
        self.invalid(changed(('backlog', 0, 'type'), 'Task'), 'Invalid backlog item type.')

    # EP17-88: Reject ('backlog', 0, 'title') = ''.
    def test_ep17_88_backlog_title(self):
        self.invalid(changed(('backlog', 0, 'title'), ''), 'Invalid length for backlog title.')

    # EP17-89: Reject ('backlog', 0, 'description') = ''.
    def test_ep17_89_backlog_description(self):
        self.invalid(changed(('backlog', 0, 'description'), ''), 'Invalid length for backlog description.')

    # EP17-90: Reject ('backlog', 0, 'priority') = False.
    def test_ep17_90_backlog_priority_wrong(self):
        self.invalid(changed(('backlog', 0, 'priority'), False), 'Invalid backlog priority.')

    # EP17-91: Reject ('backlog', 0, 'priority') = 4.
    def test_ep17_91_backlog_priority_range(self):
        self.invalid(changed(('backlog', 0, 'priority'), 4), 'Invalid backlog priority.')

    # EP17-92: Priority optional for backlog items.
    def test_ep17_92_backlog_without_priority(self):
        self.valid(deleted(("backlog",0,"priority")))

    # EP17-93: Reject ('acceptance_criteria',) = [].
    def test_ep17_93_criteria_non_dict(self):
        self.invalid(changed(('acceptance_criteria',), []), 'Acceptance criteria must be a dictionary.')

    # EP17-94: Reject ('acceptance_criteria', 'US05') = 'text'.
    def test_ep17_94_criteria_not_list(self):
        self.invalid(changed(('acceptance_criteria', 'US05'), 'text'), 'Acceptance criteria must be lists.')

    # EP17-95: Reject ('acceptance_criteria', 'US05') = [''].
    def test_ep17_95_criteria_blank(self):
        self.invalid(changed(('acceptance_criteria', 'US05'), ['']), 'Invalid length for acceptance criterion.')

    # EP17-96: Reject ('acceptance_criteria',) = {' ': ['Something']}.
    def test_ep17_96_criteria_id(self):
        self.invalid(changed(('acceptance_criteria',), {' ': ['Something']}), 'Invalid length for user story ID.')

    # EP17-97: Reject ('milestones', 0, 'project_id') = 99.
    def test_ep17_97_milestone_project(self):
        self.invalid(changed(('milestones', 0, 'project_id'), 99), 'Milestone references an unknown project.')

    # EP17-98: Reject ('milestones', 0, 'name') = 'ab'.
    def test_ep17_98_milestone_name(self):
        self.invalid(changed(('milestones', 0, 'name'), 'ab'), 'Invalid length for milestone name.')

    # EP17-99: Reject ('milestones', 0, 'description') = ''.
    def test_ep17_99_milestone_desc(self):
        self.invalid(changed(('milestones', 0, 'description'), ''), 'Invalid length for milestone description.')

    # EP17-100: Duplicate milestone name in same project.
    def test_ep17_100_milestone_duplicate(self):
        d=data(); d["milestones"].append(milestone(2))
        self.invalid(d,"Duplicate milestone name.")

    # EP17-101: Reject ('milestones', 0, 'target_date') = '2027-01-01'.
    def test_ep17_101_milestone_date(self):
        self.invalid(changed(('milestones', 0, 'target_date'), '2027-01-01'), 'Milestone target date is outside the project.')

    # EP17-102: Reject ('milestones', 0, 'status') = 'Unknown'.
    def test_ep17_102_milestone_status(self):
        self.invalid(changed(('milestones', 0, 'status'), 'Unknown'), 'Invalid milestone status.')

    # EP17-103: Reject ('bookmarks',) = {}.
    def test_ep17_103_bookmarks_type(self):
        self.invalid(changed(('bookmarks',), {}), 'bookmarks must be a list.')

    # EP17-104: Reject ('history',) = {}.
    def test_ep17_104_history_type(self):
        self.invalid(changed(('history',), {}), 'history must be a list.')

    # EP17-105: Snapshot is deeply independent of live lists and records.
    def test_ep17_105_collect_copy(self):
        d=data(); saved=self.dm.collect_data(d)
        self.assertEqual(saved,d); self.assertIsNot(saved,d)
        saved["projects"][0]["name"]="Changed"
        self.assertEqual(d["projects"][0]["name"],"First project")

    # EP17-106: collect_data must reject invalid input.
    def test_ep17_106_collect_invalid(self):
        with self.assertRaises(ValueError):
            self.dm.collect_data({})

    # EP17-107: Restore lists and dictionaries in place; no snapshot aliasing.
    def test_ep17_107_restore_success(self):
        d=data(); targets=self.targets(); targets["acceptance_criteria"]={"old":[]}
        self.restored(d,targets)

    # EP17-108: Clear preexisting shared lists with empty save.
    def test_ep17_108_restore_empty(self):
        self.restored(empty(),self.targets())

    # EP17-109: Invalid stored data does not modify targets.
    def test_ep17_109_restore_invalid_data(self):
        self.invalid_restore({},self.targets())

    # EP17-110: Reject malformed restore targets.
    def test_ep17_110_restore_not_dict(self):
        self.invalid_restore(data(),[])

    # EP17-111: Missing a core restore target.
    def test_ep17_111_restore_missing_target(self):
        targets=self.targets(); del targets["tasks"]
        self.invalid_restore(data(),targets)

    # EP17-112: Requested target absent from snapshot.
    def test_ep17_112_restore_missing_saved(self):
        targets=self.targets(); targets["unknown"]=[]
        self.invalid_restore(data(),targets)

    # EP17-113: Reject mismatched target type before changing any lists.
    def test_ep17_113_restore_type(self):
        targets=self.targets(); targets["team_members"]={}
        self.invalid_restore(data(),targets)

    # EP17-114: Reject two target names using same list object.
    def test_ep17_114_restore_alias(self):
        targets=self.targets(); targets["tasks"]=targets["projects"]
        self.invalid_restore(data(),targets)

    # EP17-115: Failed validation does not overwrite previous good file.
    def test_ep17_115_invalid_save(self):
        self.invalid_save(changed(("tasks",0,"dependencies"),[99]))

    # EP17-116: Second successful save replaces old file.
    def test_ep17_116_overwrite(self):
        self.dm.save_data(empty()); self.roundtrip(data())

    # EP17-117: Injected os.replace error preserves previous file and cleans temp.
    def test_ep17_117_replace_failure(self):
        self.dm.save_data(empty()); before=self.path.read_bytes()
        with patch("source.data_manager.os.replace",side_effect=OSError("simulated")):
            with self.assertRaises(OSError):
                self.dm.save_data(data())
        self.assertEqual(self.path.read_bytes(),before)
        self.assertEqual(list(self.path.parent.glob("*.tmp")),[])

    # EP17-118: Injected dump error preserves original and cleans temporary file.
    def test_ep17_118_write_failure(self):
        self.dm.save_data(empty()); before=self.path.read_bytes()
        with patch("source.data_manager.json.dump",side_effect=OSError("simulated")):
            with self.assertRaises(OSError):
                self.dm.save_data(data())
        self.assertEqual(self.path.read_bytes(),before)
        self.assertEqual(list(self.path.parent.glob("*.tmp")),[])

    # EP17-119: File creation failure before temporary_path is assigned.
    def test_ep17_119_temp_creation_failure(self):
        with patch("source.data_manager.NamedTemporaryFile",side_effect=OSError("simulated")):
            with self.assertRaises(OSError):
                self.dm.save_data(data())
        self.assertFalse(self.path.exists())
        self.assertEqual(list(self.path.parent.glob("*.tmp")),[])

    # EP17-120: Loading a nonexistent file raises FileNotFoundError.
    def test_ep17_120_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            self.dm.load_data()

    # EP17-121: Malformed JSON file is rejected unchanged.
    def test_ep17_121_corrupt_json(self):
        self.invalid_load(b'{"projects":')

    # EP17-122: Duplicate keys at any object level are rejected.
    def test_ep17_122_duplicate_json(self):
        self.invalid_load(b'{"projects":[],"tasks":[],"team_members":[],"extra":{"x":1,"x":2}}')

    # EP17-123: Non UTF-8 input is rejected.
    def test_ep17_123_bad_encoding(self):
        self.invalid_load(b"\xff\xfe")

    # EP17-124: Valid JSON syntax with invalid data structure is rejected.
    def test_ep17_124_invalid_loaded_data(self):
        self.invalid_load(b'{"projects":[],"tasks":[]}')

if __name__ == "__main__":
    unittest.main()
