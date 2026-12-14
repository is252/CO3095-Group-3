# CO3095 – Project Structure

This is our proposed project structure, based on the lecturer's labs and coursework requirements, adapted to our 36 user stories.

## 1. Source Code Structure

All implementation goes inside the `source` package.

| Python file | User stories |
|---|---|
| user.py | US01 – User Registration, US02 – User Login, US28 – Update Personal Profile, US34 – Failed Login Monitoring |
| project.py | US03 – Project Creation, US04 – Project Management, US31 – Bookmarks, US35 – Project History |
| team_member.py | US05 – Team Member Registration, US06 – Project Team Assignment, US33 – Project Access |
| task.py | US07 – Task Creation, US08 – Task Assignment, US09 – Task Status Management, US10 – Task Search, US12 – Overdue Task Detection, US13 – Task Dependency Management, US18 – Task Reassignment, US24 – Subtask Management, US25 – Test Result Tracking, US26 – Task Comments |
| sprint.py | US11 – Sprint Planning, US14 – Sprint Performance, US32 – Sprint Meetings |
| budget.py | US15 – Budget Management |
| report.py | US16 – Project Health Reports, US36 – Work Progress Calculation |
| data_manager.py | US17 – Data Persistence |
| bug.py | US19 – Bug Reporting, US20 – Bug Severity |
| backlog.py | US21 – Backlog Management, US22 – Backlog Prioritisation, US23 – Acceptance Criteria |
| release.py | US27 – Release Management |
| milestone.py | US29 – Project Milestone Tracking |
| permissions.py | US30 – Project Permissions |

## 2. Testing Structure

Each member should create their own Python package using their university student ID.

```
student_id/
└── test/
    ├── blackbox/
    │   ├── equivalence_partitioning/
    │   ├── boundary_value_analysis/
    │   ├── category_partition/
    │   └── random_testing/
    │
    └── whitebox/
        ├── condition_testing/
        ├── loop_testing/
        ├── statement_testing/
        ├── branch_testing/
        ├── mutation_testing/
        ├── symbolic_testing/
        └── concolic_testing/
```

- Include `__init__.py` in each Python package.
- Name test files according to the user story, e.g. `test_us07.py`.
- Include category partition specifications and generated TSL files.
- Measure test coverage separately for each testing technique.
- Apply all required testing techniques to your developed functions.

## 3. Overall Project Structure

```
CO3095-Group-3/
├── source/
├── student_id_1/
├── student_id_2/
├── student_id_3/
├── student_id_4/
├── main.py
├── .gitignore
├── README.md
└── PROJECT_STRUCTURE.md
```

The `main.py` file will contain our text-based interface.

## 4. GitHub and Development

- Implement each user story in its relevant source file.
- Add a comment above each function identifying its user story.
- Use a separate issue-linked branch for each user story.
- Use meaningful commit messages.
- Test your code before pushing.
- Review each other's code before merging.
- Keep branches after merging.
- Update your progress on the GitHub Project board.

## 5. Project Backbone and Integration

The coursework requires a shared backbone of classes and functions corresponding to our user stories.

We need to agree on shared classes, function names, parameters and data formats before integrating our implementations.

For examples of the implementation and testing structure, look at the `US07-TaskCreation` and `US10-TaskSearch` branches.

## 6. Teaching Materials

- Coursework brief – project backbone, testing packages and GitHub requirements.
- Lecture 3 – Scrum and configuration management.
- Lab 8 – source packages, testing packages and test coverage.
- Lab 9 – statement, branch and mutation testing.

The specific source file names and user story allocations are our proposed group design.