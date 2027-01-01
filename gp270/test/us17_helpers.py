"""US17 independent fixtures; all file operations use a private temporary directory."""
import json
import re
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from source.data_manager import DataManager

def account(username, email):
    # Synthetic hash-shaped fixture, not a real user's credential.
    return {"username": username, "email": email, "salt": "a"*32, "password_hash": "b"*64}

def project(pid, name):
    return {"project_id":pid,"name":name,"budget":100,"start_date":"2026-12-01",
            "end_date":"2026-12-31","priority":"Medium","status":"Active"}

def task(tid, pid, deps=None):
    return {"task_id":tid,"project_id":pid,"name":f"Task {tid}","description":"Development",
            "priority":"Medium","deadline":"2026-12-15","estimated_hours":10,
            "required_skills":["Python"],"dependencies":list(deps or []),
            "status":"To Do","assigned_member":None}

def member(mid, name, pids=None):
    return {"member_id":mid,"username":name,"role":"Developer","skills":["Python"],
            "available":True,"available_hours":20,"project_ids":list(pids or [])}

def milestone(mid=1):
    return {"milestone_id":mid,"project_id":1,"name":"Release",
            "description":"First release","target_date":"2026-12-15","status":"To Do"}

def data(full=True):
    d = {"projects":[project(1,"First project"),project(2,"Second project")],
         "tasks":[task(1,1), task(2,1,[1]), task(3,2)],
         "team_members":[member(1,"Alice",[1,2]),member(2,"Bob",[1])]}
    if full:
        d.update({"users":[account("Alice","alice@example.com"),account("Bob","bob@example.com")],
                  "backlog":[{"id":1,"type":"Feature Request","title":"Feature","description":"Build it","priority":1}],
                  "acceptance_criteria":{"US05":["Register valid users"]},
                  "milestones":[milestone()],"bookmarks":[],"history":[]})
        d["tasks"][0]["subtasks"] = [{"subtask_id":1,"parent_task_id":1,"name":"Test subtask",
                                      "description":"Check it","status":"To Do"}]
    return d

def empty():
    return {"projects":[],"tasks":[],"team_members":[]}

def changed(path, value):
    d = data()
    obj = d
    for key in path[:-1]:
        obj = obj[key]
    obj[path[-1]]=value
    return d

def deleted(path):
    d = data()
    obj = d
    for key in path[:-1]:
        obj = obj[key]
    del obj[path[-1]]
    return d

def uk_data():
    d = data()
    for p in d["projects"]:
        p["start_date"] = "01/12/2026"
        p["end_date"] = "31/12/2026"
    for t in d["tasks"]:
        t["deadline"] = "15/12/2026"
    for m in d["milestones"]:
        m["target_date"] = "15/12/2026"
    return d

class PersistenceAssertions:
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name)/"project.json"
        self.dm = DataManager(self.path)

    def valid(self, d):
        old = deepcopy(d)
        self.assertIs(self.dm.validate_data(d), True)
        self.assertEqual(d, old)

    def invalid(self, d, message=None):
        if message is None:
            with self.assertRaises(ValueError):
                self.dm.validate_data(d)
        else:
            with self.assertRaisesRegex(ValueError, "^"+re.escape(message)+"$"):
                self.dm.validate_data(d)

    def roundtrip(self, d):
        expected = deepcopy(d)
        self.dm.save_data(d)
        self.assertTrue(self.path.is_file())
        self.assertEqual(json.loads(self.path.read_text(encoding="utf-8")), expected)
        self.assertEqual(self.dm.load_data(), expected)
        self.assertEqual(d, expected)
        self.assertEqual(list(self.path.parent.glob("*.tmp")), [])

    def invalid_save(self, d):
        self.dm.save_data(empty())
        before = self.path.read_bytes()
        with self.assertRaises(ValueError):
            self.dm.save_data(d)
        self.assertEqual(self.path.read_bytes(), before)
        self.assertEqual(list(self.path.parent.glob("*.tmp")), [])

    def invalid_load(self, raw):
        self.path.write_bytes(raw)
        with self.assertRaises(ValueError):
            self.dm.load_data()
        self.assertEqual(self.path.read_bytes(), raw)

    def targets(self):
        return {"projects":[{"old":"project"}],"tasks":[{"old":"task"}],
                "team_members":[{"old":"member"}]}

    def invalid_restore(self, d, targets):
        before = deepcopy(targets)
        with self.assertRaises(ValueError):
            self.dm.restore_data(d, targets)
        self.assertEqual(targets, before)

    def restored(self, d, targets):
        old_refs = dict(targets)
        expected = {k:deepcopy(d[k]) for k in targets}
        self.dm.restore_data(d,targets)
        self.assertEqual(targets, expected)
        for k in targets:
            self.assertIs(targets[k], old_refs[k])
        # A nested change to the restored state must not modify source data.
        if targets["projects"]:
            targets["projects"][0]["name"] = "Changed after restore"
            self.assertEqual(d["projects"], expected["projects"])
