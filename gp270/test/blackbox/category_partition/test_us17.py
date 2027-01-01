import json
import unittest
from copy import deepcopy
from pathlib import Path
from unittest.mock import patch
from source.data_manager import DataManager
from gp270.test.us17_helpers import (PersistenceAssertions, account, project, task, member, milestone, data, empty, changed, deleted, uk_data)


class TestUS17CP(PersistenceAssertions, unittest.TestCase):
    # CP17-01: Supplemental valid validation scenario: valid core. Valid data with only the three core collections.
    def test_cp17_01_us17_validate_valid_core(self):
        self.roundtrip(data(False))

    # CP17-02: Validate spec: all categories valid. Valid data with known optional collections.
    def test_cp17_02_us17_validate_valid_full(self):
        self.roundtrip(data())

    # CP17-03: Supplemental valid validation scenario: empty. Valid empty dataset.
    def test_cp17_03_us17_validate_empty(self):
        self.roundtrip(empty())

    # CP17-04: Supplemental valid validation scenario: uk date. Explicit UK date configuration matches Reda’s revised format.
    def test_cp17_04_us17_validate_uk_date(self):
        self.dm=DataManager(self.path,date_format="%d/%m/%Y")
        self.roundtrip(uk_data())

    # CP17-05: Supplemental valid validation scenario: started finished dependency. A started task whose dependency is completed is valid.
    def test_cp17_05_us17_validate_started_finished_dependency(self):
        d=data(); d["tasks"][0].update(status="Completed",assigned_member=1); d["tasks"][1]["status"]="In Progress"
        self.valid(d)

    # CP17-06: Validate spec: non dict. Reject non-dictionary root.
    def test_cp17_06_us17_validate_non_dict(self):
        self.invalid([], "Project data must be a dictionary.")

    # CP17-07: Validate spec: missing projects. Missing core collection projects.
    def test_cp17_07_us17_validate_missing_projects(self):
        self.invalid(deleted(('projects',)), 'projects must be a list.')

    # CP17-08: Validate spec: wrong tasks. Reject ('tasks',) = {}.
    def test_cp17_08_us17_validate_wrong_tasks(self):
        self.invalid(changed(('tasks',), {}), 'tasks must be a list.')

    # CP17-09: Validate spec: wrong team members. Reject ('team_members',) = {}.
    def test_cp17_09_us17_validate_wrong_team_members(self):
        self.invalid(changed(('team_members',), {}), 'team_members must be a list.')

    # CP17-10: Validate spec: non json. Unsupported object cannot be saved.
    def test_cp17_10_us17_validate_non_json(self):
        d=data(); d["future"]={1,2}
        self.invalid(d, "Data must contain valid JSON values.")

    # CP17-11: Validate spec: lossy json. Tuple and non-string keys would change value on JSON conversion.
    def test_cp17_11_us17_validate_lossy_json(self):
        for value in ((1,2), {1:"x"}):
            with self.subTest(value=value):
                d=data(); d["future"]=value
                self.invalid(d, "Data must contain valid JSON values.")

    # CP17-12: Validate spec: nonfinite. Reject nonfinite numbers including nested values.
    def test_cp17_12_us17_validate_nonfinite(self):
        for value in (float("nan"),float("inf"),float("-inf")):
            with self.subTest(value=value):
                self.invalid(changed(("projects",0,"budget"),value), "Data must contain valid JSON values.")

    # CP17-13: Validate spec: recursive. Reject a cyclic Python container rather than looping.
    def test_cp17_13_us17_validate_recursive(self):
        d=data(); d["extra"]=d
        self.invalid(d, "Data must contain valid JSON values.")

    # CP17-14: Validate spec: plaintext. Reject plaintext password fields anywhere, case insensitive.
    def test_cp17_14_us17_validate_plaintext(self):
        d=data(); d["future"]=[{"nested":{"PASSWORD":"example"}}]
        self.invalid(d, "Plaintext password fields must not be saved.")

    # CP17-15: Validate spec: record not dict. Reject ('projects', 0) = 0.
    def test_cp17_15_us17_validate_record_not_dict(self):
        self.invalid(changed(('projects', 0), 0), 'Invalid record in projects.')

    # CP17-16: Validate spec: missing field. Missing required field.
    def test_cp17_16_us17_validate_missing_field(self):
        self.invalid(deleted(("tasks",0,"description")), "Missing description in tasks.")

    # CP17-17: Validate spec: bool id. Reject ('projects', 0, 'project_id') = True.
    def test_cp17_17_us17_validate_bool_id(self):
        self.invalid(changed(('projects', 0, 'project_id'), True), 'Invalid project_id in projects.')

    # CP17-18: Validate spec: negative id. Reject ('projects', 0, 'project_id') = 0.
    def test_cp17_18_us17_validate_negative_id(self):
        self.invalid(changed(('projects', 0, 'project_id'), 0), 'Invalid ID in projects.')

    # CP17-19: Validate spec: duplicate id. Reject ('projects', 1, 'project_id') = 1.
    def test_cp17_19_us17_validate_duplicate_id(self):
        self.invalid(changed(('projects', 1, 'project_id'), 1), 'Duplicate ID in projects.')

    # CP17-20: Validate spec: short project name. Reject ('projects', 0, 'name') = 'ab'.
    def test_cp17_20_us17_validate_short_project_name(self):
        self.invalid(changed(('projects', 0, 'name'), 'ab'), 'Invalid length for project name.')

    # CP17-21: Validate spec: duplicate project name. Reject ('projects', 1, 'name') = ' first PROJECT '.
    def test_cp17_21_us17_validate_duplicate_project_name(self):
        self.invalid(changed(('projects', 1, 'name'), ' first PROJECT '), 'Duplicate project name.')

    # CP17-22: Validate spec: budget negative. Reject ('projects', 0, 'budget') = -1.
    def test_cp17_22_us17_validate_budget_negative(self):
        self.invalid(changed(('projects', 0, 'budget'), -1), 'Project budget must be between 0 and 1000000.')

    # CP17-23: Validate spec: project priority. Reject ('projects', 0, 'priority') = 'Urgent'.
    def test_cp17_23_us17_validate_project_priority(self):
        self.invalid(changed(('projects', 0, 'priority'), 'Urgent'), 'Invalid project priority.')

    # CP17-24: Validate spec: invalid date. Reject ('projects', 0, 'start_date') = '2026-13-01'.
    def test_cp17_24_us17_validate_invalid_date(self):
        self.invalid(changed(('projects', 0, 'start_date'), '2026-13-01'), 'Invalid date: expected %Y-%m-%d.')

    # CP17-25: Validate spec: reversed date. Reject ('projects', 0, 'end_date') = '2026-11-30'.
    def test_cp17_25_us17_validate_reversed_date(self):
        self.invalid(changed(('projects', 0, 'end_date'), '2026-11-30'), 'Project end date precedes its start date.')

    # CP17-26: Validate spec: member duplicate. Reject ('team_members', 1, 'username') = 'ALICE'.
    def test_cp17_26_us17_validate_member_duplicate(self):
        self.invalid(changed(('team_members', 1, 'username'), 'ALICE'), 'Duplicate team member username.')

    # CP17-27: Validate spec: member inconsistent. Reject ('team_members', 0, 'available') = False.
    def test_cp17_27_us17_validate_member_inconsistent(self):
        self.invalid(changed(('team_members', 0, 'available'), False), 'Inconsistent member availability.')

    # CP17-28: Validate spec: member duplicate skill. Reject ('team_members', 0, 'skills') = ['Python', ' Python '].
    def test_cp17_28_us17_validate_member_duplicate_skill(self):
        self.invalid(changed(('team_members', 0, 'skills'), ['Python', ' Python ']), 'Duplicate team member skill.')

    # CP17-29: Validate spec: member unknown project. Reject ('team_members', 0, 'project_ids') = [99].
    def test_cp17_29_us17_validate_member_unknown_project(self):
        self.invalid(changed(('team_members', 0, 'project_ids'), [99]), 'Unknown ID in member project IDs.')

    # CP17-30: Validate spec: unknown account. Integration regression: when users are included, a member must refer to a registered user.
    def test_cp17_30_us17_validate_unknown_account(self):
        d=data(); d["team_members"][0]["username"]="Unregistered"
        self.invalid(d, "Team member references an unknown user account.")

    # CP17-31: Validate spec: task project. Reject ('tasks', 0, 'project_id') = 99.
    def test_cp17_31_us17_validate_task_project(self):
        self.invalid(changed(('tasks', 0, 'project_id'), 99), 'Task references an unknown project.')

    # CP17-32: Validate spec: task duplicate name. Reject ('tasks', 1, 'name') = 'task 1'.
    def test_cp17_32_us17_validate_task_duplicate_name(self):
        self.invalid(changed(('tasks', 1, 'name'), 'task 1'), 'Duplicate task name within the project.')

    # CP17-33: Validate spec: task status. Reject ('tasks', 0, 'status') = 'Paused'.
    def test_cp17_33_us17_validate_task_status(self):
        self.invalid(changed(('tasks', 0, 'status'), 'Paused'), 'Invalid task status.')

    # CP17-34: Validate spec: archived unfinished. Reject ('projects', 0, 'status') = 'Archived'.
    def test_cp17_34_us17_validate_archived_unfinished(self):
        self.invalid(changed(('projects', 0, 'status'), 'Archived'), 'Archived project contains an unfinished task.')

    # CP17-35: Validate spec: task zero hours. Reject ('tasks', 0, 'estimated_hours') = 0.
    def test_cp17_35_us17_validate_task_zero_hours(self):
        self.invalid(changed(('tasks', 0, 'estimated_hours'), 0), 'Task hours must be greater than 0 and at most 1000.')

    # CP17-36: Validate spec: task deadline after. Reject ('tasks', 0, 'deadline') = '2027-01-01'.
    def test_cp17_36_us17_validate_task_deadline_after(self):
        self.invalid(changed(('tasks', 0, 'deadline'), '2027-01-01'), 'Task deadline is outside the project.')

    # CP17-37: Validate spec: assigned not in project. Reject ('tasks', 2, 'assigned_member') = 2.
    def test_cp17_37_us17_validate_assigned_not_in_project(self):
        self.invalid(changed(('tasks', 2, 'assigned_member'), 2), 'Assigned member does not belong to the project.')

    # CP17-38: Validate spec: completed unassigned. Reject ('tasks', 0, 'status') = 'Completed'.
    def test_cp17_38_us17_validate_completed_unassigned(self):
        self.invalid(changed(('tasks', 0, 'status'), 'Completed'), 'Completed task has no assigned member.')

    # CP17-39: Validate spec: unknown dependency. Reject ('tasks', 0, 'dependencies') = [99].
    def test_cp17_39_us17_validate_unknown_dependency(self):
        self.invalid(changed(('tasks', 0, 'dependencies'), [99]), 'Unknown ID in task dependencies.')

    # CP17-40: Validate spec: duplicate dependency. Reject ('tasks', 1, 'dependencies') = [1, 1].
    def test_cp17_40_us17_validate_duplicate_dependency(self):
        self.invalid(changed(('tasks', 1, 'dependencies'), [1, 1]), 'Duplicate ID in task dependencies.')

    # CP17-41: Validate spec: cross dependency. Reject ('tasks', 0, 'dependencies') = [3].
    def test_cp17_41_us17_validate_cross_dependency(self):
        self.invalid(changed(('tasks', 0, 'dependencies'), [3]), 'Cross-project dependency detected.')

    # CP17-42: Validate spec: mutual cycle. Reject ('tasks', 0, 'dependencies') = [2].
    def test_cp17_42_us17_validate_mutual_cycle(self):
        self.invalid(changed(('tasks', 0, 'dependencies'), [2]), 'Circular task dependency detected.')

    # CP17-43: Validate spec: started unfinished. Integration regression: US09 disallows starting a task with unfinished dependencies.
    def test_cp17_43_us17_validate_started_unfinished(self):
        d=data(); d["tasks"][1]["status"]="In Progress"
        self.invalid(d, "Started task has an unfinished dependency.")

    # CP17-44: Validate spec: subtask parent. Reject ('tasks', 0, 'subtasks', 0, 'parent_task_id') = 2.
    def test_cp17_44_us17_validate_subtask_parent(self):
        self.invalid(changed(('tasks', 0, 'subtasks', 0, 'parent_task_id'), 2), 'Invalid subtask parent.')

    # CP17-45: Validate spec: username short. Reject ('users', 0, 'username') = 'Ab'.
    def test_cp17_45_us17_validate_username_short(self):
        self.invalid(changed(('users', 0, 'username'), 'Ab'), 'Invalid registered username.')

    # CP17-46: Validate spec: email no at. Reject ('users', 0, 'email') = 'alice.example.com'.
    def test_cp17_46_us17_validate_email_no_at(self):
        self.invalid(changed(('users', 0, 'email'), 'alice.example.com'), 'Invalid registered email.')

    # CP17-47: Validate spec: duplicate email. Reject ('users', 1, 'email') = 'ALICE@EXAMPLE.COM'.
    def test_cp17_47_us17_validate_duplicate_email(self):
        self.invalid(changed(('users', 1, 'email'), 'ALICE@EXAMPLE.COM'), 'Duplicate registered username or email.')

    # CP17-48: Validate spec: short salt. Reject ('users', 0, 'salt') = 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'.
    def test_cp17_48_us17_validate_short_salt(self):
        self.invalid(changed(('users', 0, 'salt'), 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'), 'Invalid password salt.')

    # CP17-49: Validate spec: short hash. Reject ('users', 0, 'password_hash') = 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'.
    def test_cp17_49_us17_validate_short_hash(self):
        self.invalid(changed(('users', 0, 'password_hash'), 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'), 'Invalid password hash.')

    # CP17-50: Validate spec: backlog type. Reject ('backlog', 0, 'type') = 'Task'.
    def test_cp17_50_us17_validate_backlog_type(self):
        self.invalid(changed(('backlog', 0, 'type'), 'Task'), 'Invalid backlog item type.')

    # CP17-51: Validate spec: backlog priority range. Reject ('backlog', 0, 'priority') = 4.
    def test_cp17_51_us17_validate_backlog_priority_range(self):
        self.invalid(changed(('backlog', 0, 'priority'), 4), 'Invalid backlog priority.')

    # CP17-52: Validate spec: criteria non dict. Reject ('acceptance_criteria',) = [].
    def test_cp17_52_us17_validate_criteria_non_dict(self):
        self.invalid(changed(('acceptance_criteria',), []), 'Acceptance criteria must be a dictionary.')

    # CP17-53: Validate spec: milestone project. Reject ('milestones', 0, 'project_id') = 99.
    def test_cp17_53_us17_validate_milestone_project(self):
        self.invalid(changed(('milestones', 0, 'project_id'), 99), 'Milestone references an unknown project.')

    # CP17-54: Validate spec: milestone duplicate. Duplicate milestone name in same project.
    def test_cp17_54_us17_validate_milestone_duplicate(self):
        d=data(); d["milestones"].append(milestone(2))
        self.invalid(d,"Duplicate milestone name.")

    # CP17-55: Validate spec: history type. Reject ('history',) = {}.
    def test_cp17_55_us17_validate_history_type(self):
        self.invalid(changed(('history',), {}), 'history must be a list.')

    # CP17-56: Save spec: preserve unknown. Preserve JSON-compatible future collections and Unicode text (new bug and budget shapes).
    def test_cp17_56_us17_save_preserve_unknown(self):
        d = data()
        d["bugs"] = [{"bug_id":1,"title":"Défaut","description":"Issue","project_id":1,"severity":"High"}]
        d["budgets"] = [{"project_id":1,"allocated_budget":100,"expenditure":10}]
        d["test_results"] = [{"result_id":1,"task_id":1,"test_id":"EP05-01","outcome":"Passed"}]
        d["future"] = {"values":[None, True, 7, "日本語"]}
        self.roundtrip(d)

    # CP17-57: Save spec: overwrite. Second successful save replaces old file.
    def test_cp17_57_us17_save_overwrite(self):
        self.dm.save_data(empty()); self.roundtrip(data())

    # CP17-58: Save spec: invalid save. Failed validation does not overwrite previous good file.
    def test_cp17_58_us17_save_invalid_save(self):
        self.invalid_save(changed(("tasks",0,"dependencies"),[99]))

    # CP17-59: Save spec: replace failure. Injected os.replace error preserves previous file and cleans temp.
    def test_cp17_59_us17_save_replace_failure(self):
        self.dm.save_data(empty()); before=self.path.read_bytes()
        with patch("source.data_manager.os.replace",side_effect=OSError("simulated")):
            with self.assertRaises(OSError):
                self.dm.save_data(data())
        self.assertEqual(self.path.read_bytes(),before)
        self.assertEqual(list(self.path.parent.glob("*.tmp")),[])

    # CP17-60: Save spec: write failure. Injected dump error preserves original and cleans temporary file.
    def test_cp17_60_us17_save_write_failure(self):
        self.dm.save_data(empty()); before=self.path.read_bytes()
        with patch("source.data_manager.json.dump",side_effect=OSError("simulated")):
            with self.assertRaises(OSError):
                self.dm.save_data(data())
        self.assertEqual(self.path.read_bytes(),before)
        self.assertEqual(list(self.path.parent.glob("*.tmp")),[])

    # CP17-61: Save spec: temp creation failure. File creation failure before temporary_path is assigned.
    def test_cp17_61_us17_save_temp_creation_failure(self):
        with patch("source.data_manager.NamedTemporaryFile",side_effect=OSError("simulated")):
            with self.assertRaises(OSError):
                self.dm.save_data(data())
        self.assertFalse(self.path.exists())
        self.assertEqual(list(self.path.parent.glob("*.tmp")),[])

    # CP17-62: Load spec: valid full. Valid data with known optional collections.
    def test_cp17_62_us17_load_valid_full(self):
        self.roundtrip(data())

    # CP17-63: Load spec: empty. Valid empty dataset.
    def test_cp17_63_us17_load_empty(self):
        self.roundtrip(empty())

    # CP17-64: Load spec: missing file. Loading a nonexistent file raises FileNotFoundError.
    def test_cp17_64_us17_load_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            self.dm.load_data()

    # CP17-65: Load spec: corrupt json. Malformed JSON file is rejected unchanged.
    def test_cp17_65_us17_load_corrupt_json(self):
        self.invalid_load(b'{"projects":')

    # CP17-66: Load spec: duplicate json. Duplicate keys at any object level are rejected.
    def test_cp17_66_us17_load_duplicate_json(self):
        self.invalid_load(b'{"projects":[],"tasks":[],"team_members":[],"extra":{"x":1,"x":2}}')

    # CP17-67: Load spec: bad encoding. Non UTF-8 input is rejected.
    def test_cp17_67_us17_load_bad_encoding(self):
        self.invalid_load(b"\xff\xfe")

    # CP17-68: Load spec: invalid loaded data. Valid JSON syntax with invalid data structure is rejected.
    def test_cp17_68_us17_load_invalid_loaded_data(self):
        self.invalid_load(b'{"projects":[],"tasks":[]}')

    # CP17-69: Restore spec: restore success. Restore lists and dictionaries in place; no snapshot aliasing.
    def test_cp17_69_us17_restore_restore_success(self):
        d=data(); targets=self.targets(); targets["acceptance_criteria"]={"old":[]}
        self.restored(d,targets)

    # CP17-70: Restore spec: restore empty. Clear preexisting shared lists with empty save.
    def test_cp17_70_us17_restore_restore_empty(self):
        self.restored(empty(),self.targets())

    # CP17-71: Restore spec: restore invalid data. Invalid stored data does not modify targets.
    def test_cp17_71_us17_restore_restore_invalid_data(self):
        self.invalid_restore({},self.targets())

    # CP17-72: Restore spec: restore not dict. Reject malformed restore targets.
    def test_cp17_72_us17_restore_restore_not_dict(self):
        self.invalid_restore(data(),[])

    # CP17-73: Restore spec: restore missing target. Missing a core restore target.
    def test_cp17_73_us17_restore_restore_missing_target(self):
        targets=self.targets(); del targets["tasks"]
        self.invalid_restore(data(),targets)

    # CP17-74: Restore spec: restore missing saved. Requested target absent from snapshot.
    def test_cp17_74_us17_restore_restore_missing_saved(self):
        targets=self.targets(); targets["unknown"]=[]
        self.invalid_restore(data(),targets)

    # CP17-75: Restore spec: restore type. Reject mismatched target type before changing any lists.
    def test_cp17_75_us17_restore_restore_type(self):
        targets=self.targets(); targets["team_members"]={}
        self.invalid_restore(data(),targets)

    # CP17-76: Restore spec: restore alias. Reject two target names using same list object.
    def test_cp17_76_us17_restore_restore_alias(self):
        targets=self.targets(); targets["tasks"]=targets["projects"]
        self.invalid_restore(data(),targets)

    # CP17-77: Roundtrip frame: ISO, empty, existing file False.
    def test_cp17_77_roundtrip_iso_empty_0(self):
        d=empty()
        self.roundtrip(d)

    # CP17-78: Roundtrip frame: ISO, empty, existing file True.
    def test_cp17_78_roundtrip_iso_empty_1(self):
        self.dm.save_data(empty())
        d=empty()
        self.roundtrip(d)

    # CP17-79: Roundtrip frame: ISO, core, existing file False.
    def test_cp17_79_roundtrip_iso_core_0(self):
        d=data(False)
        self.roundtrip(d)

    # CP17-80: Roundtrip frame: ISO, core, existing file True.
    def test_cp17_80_roundtrip_iso_core_1(self):
        self.dm.save_data(empty())
        d=data(False)
        self.roundtrip(d)

    # CP17-81: Roundtrip frame: ISO, optional, existing file False.
    def test_cp17_81_roundtrip_iso_optional_0(self):
        d=data()
        self.roundtrip(d)

    # CP17-82: Roundtrip frame: ISO, optional, existing file True.
    def test_cp17_82_roundtrip_iso_optional_1(self):
        self.dm.save_data(empty())
        d=data()
        self.roundtrip(d)

    # CP17-83: Roundtrip frame: UK, empty, existing file False.
    def test_cp17_83_roundtrip_uk_empty_0(self):
        self.dm=DataManager(self.path,date_format="%d/%m/%Y")
        d=empty()
        self.roundtrip(d)

    # CP17-84: Roundtrip frame: UK, empty, existing file True.
    def test_cp17_84_roundtrip_uk_empty_1(self):
        self.dm=DataManager(self.path,date_format="%d/%m/%Y")
        self.dm.save_data(empty())
        d=empty()
        self.roundtrip(d)

    # CP17-85: Roundtrip frame: UK, core, existing file False.
    def test_cp17_85_roundtrip_uk_core_0(self):
        self.dm=DataManager(self.path,date_format="%d/%m/%Y")
        d=uk_data()
        d={k:d[k] for k in ("projects","tasks","team_members")}
        self.roundtrip(d)

    # CP17-86: Roundtrip frame: UK, core, existing file True.
    def test_cp17_86_roundtrip_uk_core_1(self):
        self.dm=DataManager(self.path,date_format="%d/%m/%Y")
        self.dm.save_data(empty())
        d=uk_data()
        d={k:d[k] for k in ("projects","tasks","team_members")}
        self.roundtrip(d)

    # CP17-87: Roundtrip frame: UK, optional, existing file False.
    def test_cp17_87_roundtrip_uk_optional_0(self):
        self.dm=DataManager(self.path,date_format="%d/%m/%Y")
        d=uk_data()
        self.roundtrip(d)

    # CP17-88: Roundtrip frame: UK, optional, existing file True.
    def test_cp17_88_roundtrip_uk_optional_1(self):
        self.dm=DataManager(self.path,date_format="%d/%m/%Y")
        self.dm.save_data(empty())
        d=uk_data()
        self.roundtrip(d)

if __name__ == "__main__":
    unittest.main()
