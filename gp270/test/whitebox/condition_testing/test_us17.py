import json
import unittest
from copy import deepcopy
from pathlib import Path
from unittest.mock import patch
from source.data_manager import DataManager
from gp270.test.us17_helpers import (PersistenceAssertions, account, project, task, member, milestone, data, empty, changed, deleted, uk_data)


class TestUS17CT(PersistenceAssertions, unittest.TestCase):
    # CT17-01: Condition outcome/short-circuit fixture: Valid data with known optional collections.
    def test_ct17_01_valid_full(self):
        self.roundtrip(data())

    # CT17-02: Condition outcome/short-circuit fixture: Valid data with only the three core collections.
    def test_ct17_02_valid_core(self):
        self.roundtrip(data(False))

    # CT17-03: Condition outcome/short-circuit fixture: Reject non-dictionary root.
    def test_ct17_03_non_dict(self):
        self.invalid([], "Project data must be a dictionary.")

    # CT17-04: Condition outcome/short-circuit fixture: Reject ('projects',) = {}.
    def test_ct17_04_wrong_projects(self):
        self.invalid(changed(('projects',), {}), 'projects must be a list.')

    # CT17-05: Condition outcome/short-circuit fixture: Reject ('projects', 0) = 0.
    def test_ct17_05_record_not_dict(self):
        self.invalid(changed(('projects', 0), 0), 'Invalid record in projects.')

    # CT17-06: Condition outcome/short-circuit fixture: Missing required field.
    def test_ct17_06_missing_field(self):
        self.invalid(deleted(("tasks",0,"description")), "Missing description in tasks.")

    # CT17-07: Condition outcome/short-circuit fixture: Reject ('projects', 0, 'project_id') = True.
    def test_ct17_07_bool_id(self):
        self.invalid(changed(('projects', 0, 'project_id'), True), 'Invalid project_id in projects.')

    # CT17-08: Condition outcome/short-circuit fixture: Reject ('projects', 0, 'project_id') = 0.
    def test_ct17_08_negative_id(self):
        self.invalid(changed(('projects', 0, 'project_id'), 0), 'Invalid ID in projects.')

    # CT17-09: Condition outcome/short-circuit fixture: Reject ('projects', 1, 'project_id') = 1.
    def test_ct17_09_duplicate_id(self):
        self.invalid(changed(('projects', 1, 'project_id'), 1), 'Duplicate ID in projects.')

    # CT17-10: Condition outcome/short-circuit fixture: Unsupported object cannot be saved.
    def test_ct17_10_non_json(self):
        d=data(); d["future"]={1,2}
        self.invalid(d, "Data must contain valid JSON values.")

    # CT17-11: Condition outcome/short-circuit fixture: Tuple and non-string keys would change value on JSON conversion.
    def test_ct17_11_lossy_json(self):
        for value in ((1,2), {1:"x"}):
            with self.subTest(value=value):
                d=data(); d["future"]=value
                self.invalid(d, "Data must contain valid JSON values.")

    # CT17-12: Condition outcome/short-circuit fixture: Reject a cyclic Python container rather than looping.
    def test_ct17_12_recursive(self):
        d=data(); d["extra"]=d
        self.invalid(d, "Data must contain valid JSON values.")

    # CT17-13: Condition outcome/short-circuit fixture: Reject plaintext password fields anywhere, case insensitive.
    def test_ct17_13_plaintext(self):
        d=data(); d["future"]=[{"nested":{"PASSWORD":"example"}}]
        self.invalid(d, "Plaintext password fields must not be saved.")

    # CT17-14: Condition outcome/short-circuit fixture: Reject ('projects', 0, 'name') = 'ab'.
    def test_ct17_14_short_project_name(self):
        self.invalid(changed(('projects', 0, 'name'), 'ab'), 'Invalid length for project name.')

    # CT17-15: Condition outcome/short-circuit fixture: Reject ('projects', 0, 'name') = '@project'.
    def test_ct17_15_project_bad_start(self):
        self.invalid(changed(('projects', 0, 'name'), '@project'), 'Project name must begin with a letter or number.')

    # CT17-16: Condition outcome/short-circuit fixture: Reject ('projects', 1, 'name') = ' first PROJECT '.
    def test_ct17_16_duplicate_project_name(self):
        self.invalid(changed(('projects', 1, 'name'), ' first PROJECT '), 'Duplicate project name.')

    # CT17-17: Condition outcome/short-circuit fixture: Reject ('projects', 0, 'budget') = -1.
    def test_ct17_17_budget_negative(self):
        self.invalid(changed(('projects', 0, 'budget'), -1), 'Project budget must be between 0 and 1000000.')

    # CT17-18: Condition outcome/short-circuit fixture: Reject ('projects', 0, 'budget') = 1000001.
    def test_ct17_18_budget_large(self):
        self.invalid(changed(('projects', 0, 'budget'), 1000001), 'Project budget must be between 0 and 1000000.')

    # CT17-19: Condition outcome/short-circuit fixture: Reject ('projects', 0, 'priority') = 'Urgent'.
    def test_ct17_19_project_priority(self):
        self.invalid(changed(('projects', 0, 'priority'), 'Urgent'), 'Invalid project priority.')

    # CT17-20: Condition outcome/short-circuit fixture: Reject ('projects', 0, 'status') = 'Paused'.
    def test_ct17_20_project_status(self):
        self.invalid(changed(('projects', 0, 'status'), 'Paused'), 'Invalid project status.')

    # CT17-21: Condition outcome/short-circuit fixture: Reject ('projects', 0, 'start_date') = '2026-13-01'.
    def test_ct17_21_invalid_date(self):
        self.invalid(changed(('projects', 0, 'start_date'), '2026-13-01'), 'Invalid date: expected %Y-%m-%d.')

    # CT17-22: Condition outcome/short-circuit fixture: Reject ('projects', 0, 'start_date') = '2026-12-1'.
    def test_ct17_22_noncanonical_date(self):
        self.invalid(changed(('projects', 0, 'start_date'), '2026-12-1'), 'Invalid date: expected %Y-%m-%d.')

    # CT17-23: Condition outcome/short-circuit fixture: Reject ('projects', 0, 'end_date') = '2026-11-30'.
    def test_ct17_23_reversed_date(self):
        self.invalid(changed(('projects', 0, 'end_date'), '2026-11-30'), 'Project end date precedes its start date.')

    # CT17-24: Condition outcome/short-circuit fixture: Explicit UK date configuration matches Reda’s revised format.
    def test_ct17_24_uk_date(self):
        self.dm=DataManager(self.path,date_format="%d/%m/%Y")
        self.roundtrip(uk_data())

    # CT17-25: Condition outcome/short-circuit fixture: Reject date format outside supported choices.
    def test_ct17_25_unsupported_format(self):
        with self.assertRaisesRegex(ValueError,"Unsupported date format"):
            DataManager(self.path,date_format="%m/%d/%Y")

    # CT17-26: Condition outcome/short-circuit fixture: Reject ('team_members', 0, 'username') = '  '.
    def test_ct17_26_member_username(self):
        self.invalid(changed(('team_members', 0, 'username'), '  '), 'Invalid length for member username.')

    # CT17-27: Condition outcome/short-circuit fixture: Reject ('team_members', 1, 'username') = 'ALICE'.
    def test_ct17_27_member_duplicate(self):
        self.invalid(changed(('team_members', 1, 'username'), 'ALICE'), 'Duplicate team member username.')

    # CT17-28: Condition outcome/short-circuit fixture: Reject ('team_members', 0, 'available_hours') = -1.
    def test_ct17_28_member_negative_hours(self):
        self.invalid(changed(('team_members', 0, 'available_hours'), -1), 'Available hours cannot be negative.')

    # CT17-29: Condition outcome/short-circuit fixture: Reject ('team_members', 0, 'available') = False.
    def test_ct17_29_member_inconsistent(self):
        self.invalid(changed(('team_members', 0, 'available'), False), 'Inconsistent member availability.')

    # CT17-30: Condition outcome/short-circuit fixture: Reject ('team_members', 0, 'skills') = [12].
    def test_ct17_30_member_skill_type(self):
        self.invalid(changed(('team_members', 0, 'skills'), [12]), 'team member skill must be text.')

    # CT17-31: Condition outcome/short-circuit fixture: Reject ('team_members', 0, 'skills') = ['Python', ' Python '].
    def test_ct17_31_member_duplicate_skill(self):
        self.invalid(changed(('team_members', 0, 'skills'), ['Python', ' Python ']), 'Duplicate team member skill.')

    # CT17-32: Condition outcome/short-circuit fixture: Reject ('team_members', 0, 'project_ids') = [True].
    def test_ct17_32_member_invalid_project(self):
        self.invalid(changed(('team_members', 0, 'project_ids'), [True]), 'Invalid ID in member project IDs.')

    # CT17-33: Condition outcome/short-circuit fixture: Reject ('team_members', 0, 'project_ids') = [99].
    def test_ct17_33_member_unknown_project(self):
        self.invalid(changed(('team_members', 0, 'project_ids'), [99]), 'Unknown ID in member project IDs.')

    # CT17-34: Condition outcome/short-circuit fixture: Reject ('team_members', 0, 'project_ids') = [1, 1].
    def test_ct17_34_member_duplicate_project(self):
        self.invalid(changed(('team_members', 0, 'project_ids'), [1, 1]), 'Duplicate ID in member project IDs.')

    # CT17-35: Condition outcome/short-circuit fixture: Integration regression: when users are included, a member must refer to a registered user.
    def test_ct17_35_unknown_account(self):
        d=data(); d["team_members"][0]["username"]="Unregistered"
        self.invalid(d, "Team member references an unknown user account.")

    # CT17-36: Condition outcome/short-circuit fixture: Regression: US01/US05 lower() accepts Straße and Strasse as distinct accounts and members.
    def test_ct17_36_unicode_identity(self):
        d=data(); d["users"]=[account("Straße","a@example.com"),account("Strasse","b@example.com")]
        d["team_members"][0]["username"]="Straße"; d["team_members"][1]["username"]="Strasse"
        self.roundtrip(d)

    # CT17-37: Condition outcome/short-circuit fixture: Reject ('tasks', 0, 'project_id') = 99.
    def test_ct17_37_task_project(self):
        self.invalid(changed(('tasks', 0, 'project_id'), 99), 'Task references an unknown project.')

    # CT17-38: Condition outcome/short-circuit fixture: Reject ('tasks', 1, 'name') = 'task 1'.
    def test_ct17_38_task_duplicate_name(self):
        self.invalid(changed(('tasks', 1, 'name'), 'task 1'), 'Duplicate task name within the project.')

    # CT17-39: Condition outcome/short-circuit fixture: Reject ('tasks', 0, 'status') = 'Paused'.
    def test_ct17_39_task_status(self):
        self.invalid(changed(('tasks', 0, 'status'), 'Paused'), 'Invalid task status.')

    # CT17-40: Condition outcome/short-circuit fixture: Reject ('projects', 0, 'status') = 'Archived'.
    def test_ct17_40_archived_unfinished(self):
        self.invalid(changed(('projects', 0, 'status'), 'Archived'), 'Archived project contains an unfinished task.')

    # CT17-41: Condition outcome/short-circuit fixture: Reject ('tasks', 0, 'estimated_hours') = 0.
    def test_ct17_41_task_zero_hours(self):
        self.invalid(changed(('tasks', 0, 'estimated_hours'), 0), 'Task hours must be greater than 0 and at most 1000.')

    # CT17-42: Condition outcome/short-circuit fixture: Reject ('tasks', 0, 'estimated_hours') = 1001.
    def test_ct17_42_task_hours_large(self):
        self.invalid(changed(('tasks', 0, 'estimated_hours'), 1001), 'Task hours must be greater than 0 and at most 1000.')

    # CT17-43: Condition outcome/short-circuit fixture: Reject ('tasks', 0, 'deadline') = '2026-11-30'.
    def test_ct17_43_task_deadline_before(self):
        self.invalid(changed(('tasks', 0, 'deadline'), '2026-11-30'), 'Task deadline is outside the project.')

    # CT17-44: Condition outcome/short-circuit fixture: Reject ('tasks', 0, 'deadline') = '2027-01-01'.
    def test_ct17_44_task_deadline_after(self):
        self.invalid(changed(('tasks', 0, 'deadline'), '2027-01-01'), 'Task deadline is outside the project.')

    # CT17-45: Condition outcome/short-circuit fixture: Reject ('tasks', 0, 'assigned_member') = 99.
    def test_ct17_45_assigned_unknown(self):
        self.invalid(changed(('tasks', 0, 'assigned_member'), 99), 'Task references an unknown team member.')

    # CT17-46: Condition outcome/short-circuit fixture: Reject ('tasks', 2, 'assigned_member') = 2.
    def test_ct17_46_assigned_not_in_project(self):
        self.invalid(changed(('tasks', 2, 'assigned_member'), 2), 'Assigned member does not belong to the project.')

    # CT17-47: Condition outcome/short-circuit fixture: Reject ('tasks', 0, 'status') = 'Completed'.
    def test_ct17_47_completed_unassigned(self):
        self.invalid(changed(('tasks', 0, 'status'), 'Completed'), 'Completed task has no assigned member.')

    # CT17-48: Condition outcome/short-circuit fixture: Completed task with an assigned member and no unfinished dependencies.
    def test_ct17_48_assigned_complete(self):
        d=data(); d["tasks"][0].update(status="Completed",assigned_member=1)
        self.roundtrip(d)

    # CT17-49: Condition outcome/short-circuit fixture: Reject ('tasks', 0, 'dependencies') = [0].
    def test_ct17_49_bad_dependency(self):
        self.invalid(changed(('tasks', 0, 'dependencies'), [0]), 'Invalid ID in task dependencies.')

    # CT17-50: Condition outcome/short-circuit fixture: Reject ('tasks', 0, 'dependencies') = [99].
    def test_ct17_50_unknown_dependency(self):
        self.invalid(changed(('tasks', 0, 'dependencies'), [99]), 'Unknown ID in task dependencies.')

    # CT17-51: Condition outcome/short-circuit fixture: Reject ('tasks', 1, 'dependencies') = [1, 1].
    def test_ct17_51_duplicate_dependency(self):
        self.invalid(changed(('tasks', 1, 'dependencies'), [1, 1]), 'Duplicate ID in task dependencies.')

    # CT17-52: Condition outcome/short-circuit fixture: Reject ('tasks', 0, 'dependencies') = [3].
    def test_ct17_52_cross_dependency(self):
        self.invalid(changed(('tasks', 0, 'dependencies'), [3]), 'Cross-project dependency detected.')

    # CT17-53: Condition outcome/short-circuit fixture: Reject ('tasks', 0, 'dependencies') = [1].
    def test_ct17_53_self_cycle(self):
        self.invalid(changed(('tasks', 0, 'dependencies'), [1]), 'Circular task dependency detected.')

    # CT17-54: Condition outcome/short-circuit fixture: Integration regression: US09 disallows starting a task with unfinished dependencies.
    def test_ct17_54_started_unfinished(self):
        d=data(); d["tasks"][1]["status"]="In Progress"
        self.invalid(d, "Started task has an unfinished dependency.")

    # CT17-55: Condition outcome/short-circuit fixture: A started task whose dependency is completed is valid.
    def test_ct17_55_started_finished_dependency(self):
        d=data(); d["tasks"][0].update(status="Completed",assigned_member=1); d["tasks"][1]["status"]="In Progress"
        self.valid(d)

    # CT17-56: Condition outcome/short-circuit fixture: Reject ('tasks', 0, 'subtasks', 0, 'parent_task_id') = 2.
    def test_ct17_56_subtask_parent(self):
        self.invalid(changed(('tasks', 0, 'subtasks', 0, 'parent_task_id'), 2), 'Invalid subtask parent.')

    # CT17-57: Condition outcome/short-circuit fixture: Reject ('tasks', 0, 'subtasks', 0, 'status') = 'Unknown'.
    def test_ct17_57_subtask_status(self):
        self.invalid(changed(('tasks', 0, 'subtasks', 0, 'status'), 'Unknown'), 'Invalid subtask status.')

    # CT17-58: Condition outcome/short-circuit fixture: Reject ('users',) = {}.
    def test_ct17_58_users_type(self):
        self.invalid(changed(('users',), {}), 'Users must be a list.')

    # CT17-59: Condition outcome/short-circuit fixture: Reject ('users', 0, 'username') = 'Ab'.
    def test_ct17_59_username_short(self):
        self.invalid(changed(('users', 0, 'username'), 'Ab'), 'Invalid registered username.')

    # CT17-60: Condition outcome/short-circuit fixture: Reject ('users', 0, 'username') = 'A!b'.
    def test_ct17_60_username_symbol(self):
        self.invalid(changed(('users', 0, 'username'), 'A!b'), 'Invalid registered username.')

    # CT17-61: Condition outcome/short-circuit fixture: Reject ('users', 0, 'email') = ' '.
    def test_ct17_61_email_blank(self):
        self.invalid(changed(('users', 0, 'email'), ' '), 'Invalid registered email.')

    # CT17-62: Condition outcome/short-circuit fixture: Reject ('users', 0, 'email') = 'alice.example.com'.
    def test_ct17_62_email_no_at(self):
        self.invalid(changed(('users', 0, 'email'), 'alice.example.com'), 'Invalid registered email.')

    # CT17-63: Condition outcome/short-circuit fixture: Reject ('users', 0, 'email') = 'alice@example'.
    def test_ct17_63_email_no_dot(self):
        self.invalid(changed(('users', 0, 'email'), 'alice@example'), 'Invalid registered email.')

    # CT17-64: Condition outcome/short-circuit fixture: Reject ('users', 1, 'username') = 'ALICE'.
    def test_ct17_64_duplicate_username(self):
        self.invalid(changed(('users', 1, 'username'), 'ALICE'), 'Duplicate registered username or email.')

    # CT17-65: Condition outcome/short-circuit fixture: Reject ('users', 1, 'email') = 'ALICE@EXAMPLE.COM'.
    def test_ct17_65_duplicate_email(self):
        self.invalid(changed(('users', 1, 'email'), 'ALICE@EXAMPLE.COM'), 'Duplicate registered username or email.')

    # CT17-66: Condition outcome/short-circuit fixture: Reject ('users', 0, 'salt') = 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'.
    def test_ct17_66_short_salt(self):
        self.invalid(changed(('users', 0, 'salt'), 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'), 'Invalid password salt.')

    # CT17-67: Condition outcome/short-circuit fixture: Reject ('users', 0, 'salt') = 'zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz'.
    def test_ct17_67_nonhex_salt(self):
        self.invalid(changed(('users', 0, 'salt'), 'zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz'), 'Invalid password salt.')

    # CT17-68: Condition outcome/short-circuit fixture: Reject ('users', 0, 'password_hash') = 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'.
    def test_ct17_68_short_hash(self):
        self.invalid(changed(('users', 0, 'password_hash'), 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'), 'Invalid password hash.')

    # CT17-69: Condition outcome/short-circuit fixture: Reject ('users', 0, 'password_hash') = 'zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz'.
    def test_ct17_69_nonhex_hash(self):
        self.invalid(changed(('users', 0, 'password_hash'), 'zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz'), 'Invalid password hash.')

    # CT17-70: Condition outcome/short-circuit fixture: Reject ('backlog', 0, 'type') = 'Task'.
    def test_ct17_70_backlog_type(self):
        self.invalid(changed(('backlog', 0, 'type'), 'Task'), 'Invalid backlog item type.')

    # CT17-71: Condition outcome/short-circuit fixture: Reject ('backlog', 0, 'priority') = False.
    def test_ct17_71_backlog_priority_wrong(self):
        self.invalid(changed(('backlog', 0, 'priority'), False), 'Invalid backlog priority.')

    # CT17-72: Condition outcome/short-circuit fixture: Reject ('backlog', 0, 'priority') = 4.
    def test_ct17_72_backlog_priority_range(self):
        self.invalid(changed(('backlog', 0, 'priority'), 4), 'Invalid backlog priority.')

    # CT17-73: Condition outcome/short-circuit fixture: Priority optional for backlog items.
    def test_ct17_73_backlog_without_priority(self):
        self.valid(deleted(("backlog",0,"priority")))

    # CT17-74: Condition outcome/short-circuit fixture: Reject ('acceptance_criteria',) = [].
    def test_ct17_74_criteria_non_dict(self):
        self.invalid(changed(('acceptance_criteria',), []), 'Acceptance criteria must be a dictionary.')

    # CT17-75: Condition outcome/short-circuit fixture: Reject ('acceptance_criteria', 'US05') = 'text'.
    def test_ct17_75_criteria_not_list(self):
        self.invalid(changed(('acceptance_criteria', 'US05'), 'text'), 'Acceptance criteria must be lists.')

    # CT17-76: Condition outcome/short-circuit fixture: Reject ('acceptance_criteria', 'US05') = [''].
    def test_ct17_76_criteria_blank(self):
        self.invalid(changed(('acceptance_criteria', 'US05'), ['']), 'Invalid length for acceptance criterion.')

    # CT17-77: Condition outcome/short-circuit fixture: Reject ('milestones', 0, 'project_id') = 99.
    def test_ct17_77_milestone_project(self):
        self.invalid(changed(('milestones', 0, 'project_id'), 99), 'Milestone references an unknown project.')

    # CT17-78: Condition outcome/short-circuit fixture: Duplicate milestone name in same project.
    def test_ct17_78_milestone_duplicate(self):
        d=data(); d["milestones"].append(milestone(2))
        self.invalid(d,"Duplicate milestone name.")

    # CT17-79: Condition outcome/short-circuit fixture: Reject ('milestones', 0, 'target_date') = '2027-01-01'.
    def test_ct17_79_milestone_date(self):
        self.invalid(changed(('milestones', 0, 'target_date'), '2027-01-01'), 'Milestone target date is outside the project.')

    # CT17-80: Condition outcome/short-circuit fixture: Reject ('milestones', 0, 'status') = 'Unknown'.
    def test_ct17_80_milestone_status(self):
        self.invalid(changed(('milestones', 0, 'status'), 'Unknown'), 'Invalid milestone status.')

    # CT17-81: Condition outcome/short-circuit fixture: Reject ('bookmarks',) = {}.
    def test_ct17_81_bookmarks_type(self):
        self.invalid(changed(('bookmarks',), {}), 'bookmarks must be a list.')

    # CT17-82: Condition outcome/short-circuit fixture: Reject ('history',) = {}.
    def test_ct17_82_history_type(self):
        self.invalid(changed(('history',), {}), 'history must be a list.')

    # CT17-83: Condition outcome/short-circuit fixture: Reject malformed restore targets.
    def test_ct17_83_restore_not_dict(self):
        self.invalid_restore(data(),[])

    # CT17-84: Condition outcome/short-circuit fixture: Missing a core restore target.
    def test_ct17_84_restore_missing_target(self):
        targets=self.targets(); del targets["tasks"]
        self.invalid_restore(data(),targets)

    # CT17-85: Condition outcome/short-circuit fixture: Requested target absent from snapshot.
    def test_ct17_85_restore_missing_saved(self):
        targets=self.targets(); targets["unknown"]=[]
        self.invalid_restore(data(),targets)

    # CT17-86: Condition outcome/short-circuit fixture: Reject mismatched target type before changing any lists.
    def test_ct17_86_restore_type(self):
        targets=self.targets(); targets["team_members"]={}
        self.invalid_restore(data(),targets)

    # CT17-87: Condition outcome/short-circuit fixture: Reject two target names using same list object.
    def test_ct17_87_restore_alias(self):
        targets=self.targets(); targets["tasks"]=targets["projects"]
        self.invalid_restore(data(),targets)

    # CT17-88: Condition outcome/short-circuit fixture: Restore lists and dictionaries in place; no snapshot aliasing.
    def test_ct17_88_restore_success(self):
        d=data(); targets=self.targets(); targets["acceptance_criteria"]={"old":[]}
        self.restored(d,targets)

    # CT17-89: Condition outcome/short-circuit fixture: File creation failure before temporary_path is assigned.
    def test_ct17_89_temp_creation_failure(self):
        with patch("source.data_manager.NamedTemporaryFile",side_effect=OSError("simulated")):
            with self.assertRaises(OSError):
                self.dm.save_data(data())
        self.assertFalse(self.path.exists())
        self.assertEqual(list(self.path.parent.glob("*.tmp")),[])

    # CT17-90: Condition outcome/short-circuit fixture: Injected os.replace error preserves previous file and cleans temp.
    def test_ct17_90_replace_failure(self):
        self.dm.save_data(empty()); before=self.path.read_bytes()
        with patch("source.data_manager.os.replace",side_effect=OSError("simulated")):
            with self.assertRaises(OSError):
                self.dm.save_data(data())
        self.assertEqual(self.path.read_bytes(),before)
        self.assertEqual(list(self.path.parent.glob("*.tmp")),[])

    # CT17-91: Condition outcome/short-circuit fixture: Duplicate keys at any object level are rejected.
    def test_ct17_91_duplicate_json(self):
        self.invalid_load(b'{"projects":[],"tasks":[],"team_members":[],"extra":{"x":1,"x":2}}')

    # CT17-92: Condition outcome/short-circuit fixture: Valid JSON syntax with invalid data structure is rejected.
    def test_ct17_92_invalid_loaded_data(self):
        self.invalid_load(b'{"projects":[],"tasks":[]}')

    # CT17-93: Length >= min but > max, upper-bound operand true.
    def test_ct17_93_atomic_max_text(self):
        self.invalid(changed(("projects",0,"name"),"A"*101),"Invalid length for project name.")

    # CT17-94: ID type invalid, positive operand short-circuits.
    def test_ct17_94_invalid_id_type(self):
        self.invalid(changed(("tasks",0,"dependencies"),[True]),"Invalid ID in task dependencies.")

    # CT17-95: UK date parsed but canonical string differs.
    def test_ct17_95_uk_noncanonical(self):
        self.dm=DataManager(self.path,date_format="%d/%m/%Y")
        d=uk_data(); d["projects"][0]["start_date"]="1/12/2026"
        self.invalid(d,"Invalid date: expected %d/%m/%Y.")

    # CT17-96: Status guard: To Do with unfinished prereq is valid.
    def test_ct17_96_todo_unfinished(self):
        self.valid(data())

if __name__ == "__main__":
    unittest.main()
