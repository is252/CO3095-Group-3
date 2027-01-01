"""US13 fixtures: isolate dependency management from other user stories."""
from copy import deepcopy
import re
from source.task import Task

def manager(graph=None, statuses=None, projects=None):
    if graph is None:
        graph = {i: [] for i in range(1, 7)}
    statuses = statuses or {}
    projects = projects or {}
    return Task(tasks=[
        {"task_id": n, "project_id": projects.get(n, 2 if n == 6 else 1),
         "name": f"Task {n}", "description": "Testing", "priority": "Medium",
         "deadline": "2026-12-30", "estimated_hours": 1, "required_skills": [],
         "dependencies": list(edges), "status": statuses.get(n, "To Do"),
         "assigned_member": 1 if statuses.get(n) == "Completed" else None}
        for n, edges in graph.items()
    ])

class DependencyAssertions:
    def reject(self, m, method, args, message=None):
        before = deepcopy(m.tasks)
        if message is None:
            with self.assertRaises(ValueError):
                getattr(m, method)(*args)
        else:
            with self.assertRaisesRegex(ValueError, "^" + re.escape(message) + "$"):
                getattr(m, method)(*args)
        self.assertEqual(m.tasks, before)

    def change(self, m, method, task_id, dependency_id, expected):
        before = deepcopy(m.tasks)
        record = next(t for t in before if t["task_id"] == task_id)
        record["dependencies"] = expected
        result = getattr(m, method)(task_id, dependency_id)
        self.assertEqual(result, record)
        self.assertEqual(m.tasks, before)
        self.assertIs(result, next(t for t in m.tasks if t["task_id"] == task_id))

    def view(self, m, n, expected):
        before = deepcopy(m.tasks)
        result = m.get_dependencies(n)
        self.assertEqual(result, expected)
        result.append(999)
        self.assertEqual(m.tasks, before)
