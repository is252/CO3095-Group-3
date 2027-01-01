"""Print US13-only coverage from coverage.py's current data (not all of task.py)."""
import inspect
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from source.task import Task

FUNCTIONS = ("_find_task", "_would_create_cycle", "add_dependency",
             "remove_dependency", "get_dependencies")

def counts(report, lines):
    covered = set(report["executed_lines"]) & lines
    missing = set(report["missing_lines"]) & lines
    executed = {tuple(pair) for pair in report.get("executed_branches", [])
                if pair[0] in lines}
    missed = {tuple(pair) for pair in report.get("missing_branches", [])
              if pair[0] in lines}
    return len(covered), len(covered | missing), len(executed), len(executed | missed)

def display(report):
    totals = [0, 0, 0, 0]
    for name in FUNCTIONS:
        body, first = inspect.getsourcelines(getattr(Task,name))
        n = counts(report,set(range(first,first+len(body))))
        totals = [a+b for a,b in zip(totals,n)]
        print(name, f"statements {n[0]}/{n[1]}; branches {n[2]}/{n[3]}")
    s, st, b, bt = totals
    print("US13 statements:", f"{s}/{st} ({100*s/st:.1f}%)" if st else "N/A")
    print("US13 branches:", f"{b}/{bt} ({100*b/bt:.1f}%)" if bt else "N/A")

def main():
    import coverage
    cov = coverage.Coverage()
    cov.load()
    with TemporaryDirectory() as directory:
        path=Path(directory)/"report.json"
        cov.json_report(outfile=str(path))
        raw=json.loads(path.read_text(encoding="utf-8"))
    if not raw["meta"]["branch_coverage"]:
        raise SystemExit("Run coverage with --branch before this command.")
    matches=[report for filename, report in raw["files"].items()
             if filename.replace("\\","/").endswith("source/task.py")]
    if len(matches)!=1:
        raise SystemExit("Expected exactly one source/task.py coverage entry.")
    display(matches[0])

if __name__ == "__main__":
    main()
