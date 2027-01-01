import json
import unittest
from copy import deepcopy
from pathlib import Path
from unittest.mock import patch
from source.data_manager import DataManager
from gp270.test.us17_helpers import (PersistenceAssertions, account, project, task, member, milestone, data, empty, changed, deleted, uk_data)


class TestUS17LT(PersistenceAssertions, unittest.TestCase):
    # LT17-01: Valid empty dataset.
    def test_lt17_01_empty(self):
        self.roundtrip(empty())

    # LT17-02: Single iteration in each core and optional list.
    def test_lt17_02_one_record_each(self):
        d=data(); d["projects"]=d["projects"][:1]; d["tasks"]=d["tasks"][:1]; d["team_members"]=d["team_members"][:1]; d["team_members"][0]["project_ids"]=[1]; d["users"]=d["users"][:1]
        self.valid(d)

    # LT17-03: Valid data with known optional collections.
    def test_lt17_03_valid_full(self):
        self.roundtrip(data())

    # LT17-04: Many projects, tasks, members and corresponding users.
    def test_lt17_04_multiple_records(self):
        d=empty(); d["users"]=[]
        for n in range(1,21):
            d["projects"].append(project(n,f"Project {n}")); d["tasks"].append(task(n,n)); d["team_members"].append(member(n,f"User{n}",[n])); d["users"].append(account(f"User{n}",f"u{n}@example.com"))
        self.roundtrip(d)

    # LT17-05: Reject ('projects', 1, 'project_id') = 1.
    def test_lt17_05_duplicate_id(self):
        self.invalid(changed(('projects', 1, 'project_id'), 1), 'Duplicate ID in projects.')

    # LT17-06: Reject ('team_members', 0, 'project_ids') = [1, 1].
    def test_lt17_06_member_duplicate_project(self):
        self.invalid(changed(('team_members', 0, 'project_ids'), [1, 1]), 'Duplicate ID in member project IDs.')

    # LT17-07: Reject ('team_members', 0, 'skills') = ['Python', ' Python '].
    def test_lt17_07_member_duplicate_skill(self):
        self.invalid(changed(('team_members', 0, 'skills'), ['Python', ' Python ']), 'Duplicate team member skill.')

    # LT17-08: Reject ('tasks', 1, 'dependencies') = [1, 1].
    def test_lt17_08_duplicate_dependency(self):
        self.invalid(changed(('tasks', 1, 'dependencies'), [1, 1]), 'Duplicate ID in task dependencies.')

    # LT17-09: Reject ('users', 1, 'email') = 'ALICE@EXAMPLE.COM'.
    def test_lt17_09_duplicate_email(self):
        self.invalid(changed(('users', 1, 'email'), 'ALICE@EXAMPLE.COM'), 'Duplicate registered username or email.')

    # LT17-10: Duplicate milestone name in same project.
    def test_lt17_10_milestone_duplicate(self):
        d=data(); d["milestones"].append(milestone(2))
        self.invalid(d,"Duplicate milestone name.")

    # LT17-11: Reject plaintext password fields anywhere, case insensitive.
    def test_lt17_11_plaintext(self):
        d=data(); d["future"]=[{"nested":{"PASSWORD":"example"}}]
        self.invalid(d, "Plaintext password fields must not be saved.")

    # LT17-12: Duplicate keys at any object level are rejected.
    def test_lt17_12_duplicate_json(self):
        self.invalid_load(b'{"projects":[],"tasks":[],"team_members":[],"extra":{"x":1,"x":2}}')

    # LT17-13: Restore lists and dictionaries in place; no snapshot aliasing.
    def test_lt17_13_restore_success(self):
        d=data(); targets=self.targets(); targets["acceptance_criteria"]={"old":[]}
        self.restored(d,targets)

    # LT17-14: Clear preexisting shared lists with empty save.
    def test_lt17_14_restore_empty(self):
        self.restored(empty(),self.targets())

    # LT17-15: All optional loops execute zero iterations.
    def test_lt17_15_empty_optional_collections(self):
        d=empty(); d.update(users=[],backlog=[],milestones=[],acceptance_criteria={},bookmarks=[],history=[])
        self.valid(d)

    # LT17-16: Multiple distinct skills and nested list traversal.
    def test_lt17_16_many_skills(self):
        d=data(); d["team_members"][0]["skills"]=["Python","Git","SQL","Java","Testing"]; d["tasks"][0]["required_skills"]=["Python","Git"]; self.valid(d)

    # LT17-17: Loop exits on a late invalid record.
    def test_lt17_17_late_invalid_project(self):
        d=data(); d["projects"].append(project(3,"@Invalid")); self.invalid(d,"Project name must begin with a letter or number.")

    # LT17-18: Many edges with diamond graph; no false cycles.
    def test_lt17_18_many_dependencies(self):
        d=empty(); d["projects"]=[project(1,"Project")]; d["tasks"]=[task(1,1),task(2,1,[1]),task(3,1,[1]),task(4,1,[2,3]),task(5,1,[1,2,3,4])]; self.valid(d)

    # LT17-19: Second subtask has wrong parent.
    def test_lt17_19_late_corrupt_subtask(self):
        d=data(); d["tasks"][0]["subtasks"].append({"subtask_id":2,"parent_task_id":2,"name":"Bad parent","description":"Test","status":"To Do"}); self.invalid(d,"Invalid subtask parent.")

    # LT17-20: Multiple story IDs and criteria, including empty list.
    def test_lt17_20_many_criteria(self):
        d=data(); d["acceptance_criteria"]={"US05":["First","Second"],"US13":[],"US17":["Save"]}; self.valid(d)

    # LT17-21: Reject after processing valid preceding statements.
    def test_lt17_21_late_bad_criterion(self):
        d=data(); d["acceptance_criteria"]={"US05":["Valid",""]}; self.invalid(d,"Invalid length for acceptance criterion.")

    # LT17-22: Nested dicts and lists preserved; scans all entries.
    def test_lt17_22_deep_unknown(self):
        d=data(); d["nested"]={"a":[[1,2],{"b":[{"c":"text"},None]}]}; self.roundtrip(d)

if __name__ == "__main__":
    unittest.main()
