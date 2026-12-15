from source.project import Project

project_manager = Project()

project_manager.create_project(
    "Software Project",
    5000,
    "2026-12-15",
    "2026-12-29",
    "High"
)

print("Original project:")
print(project_manager.projects[0])

project_manager.update_project(
    1,
    name="Updated Software Project",
    budget=8000
)

print("\nUpdated project:")
print(project_manager.projects[0])

project_manager.archive_project(1)

print("\nProject status:")
print(project_manager.projects[0]["status"])

project_manager.delete_project(1)

print("\nRemaining projects:")
print(project_manager.projects)