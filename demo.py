
from source.project import Project
from source.task import Task
from pprint import pprint


project_manager = Project()

task_manager = Task(
    projects=project_manager.projects
)


def main():

    while True:

        print("\n====================================")
        print("SOFTWARE PROJECT MANAGEMENT TOOL")
        print("====================================")
        print("1. Create Project")
        print("2. Create Task")
        print("3. Search Tasks")
        print("4. View All Projects")
        print("5. View All Tasks")
        print("0. Exit")

        choice = input("Enter your choice: ").strip()

        try:

            if choice == "1":

                name = input("Project name: ")
                budget = float(input("Project budget: "))
                start_date = input("Start date (YYYY-MM-DD): ")
                end_date = input("End date (YYYY-MM-DD): ")
                priority = input("Priority (Low/Medium/High): ").title()

                project = project_manager.create_project(
                    name,
                    budget,
                    start_date,
                    end_date,
                    priority
                )

                print("\nProject created successfully.")
                pprint(project)

            elif choice == "2":

                if not project_manager.projects:
                    print("Create a project first.")
                    continue

                print("\nAvailable projects:")

                for project in project_manager.projects:
                    print(
                        project["project_id"],
                        project["name"]
                    )

                project_id = int(input("Project ID: "))
                name = input("Task name: ")
                description = input("Task description: ")
                priority = input("Priority (Low/Medium/High): ").title()
                deadline = input("Deadline (YYYY-MM-DD): ")
                estimated_hours = float(input("Estimated hours: "))

                skills_input = input(
                    "Required skills (comma separated): "
                )

                required_skills = [
                    skill.strip()
                    for skill in skills_input.split(",")
                    if skill.strip()
                ]

                dependencies_input = input(
                    "Dependency task IDs (comma separated or blank): "
                )

                dependencies = [
                    int(value.strip())
                    for value in dependencies_input.split(",")
                    if value.strip()
                ]

                task = task_manager.create_task(
                    project_id,
                    name,
                    description,
                    priority,
                    deadline,
                    estimated_hours,
                    required_skills,
                    dependencies
                )

                print("\nTask created successfully.")
                pprint(task)

            elif choice == "3":

                keyword = input("Keyword (optional): ").strip() or None

                priority = input(
                    "Priority (optional): "
                ).strip().title() or None

                status = input(
                    "Status (optional): "
                ).strip() or None

                member_input = input(
                    "Assigned member ID (optional): "
                ).strip()

                assigned_member = (
                    int(member_input) if member_input else None
                )

                deadline = input(
                    "Deadline (optional): "
                ).strip() or None

                print(
                    "Sort fields: name, priority, status, "
                    "deadline, estimated_hours"
                )

                sort_by = input(
                    "Sort by (optional): "
                ).strip() or None

                descending = input(
                    "Descending order? (y/n): "
                ).lower() == "y"

                results = task_manager.search_tasks(
                    keyword=keyword,
                    priority=priority,
                    status=status,
                    assigned_member=assigned_member,
                    deadline=deadline,
                    sort_by=sort_by,
                    descending=descending
                )

                print(f"\n{len(results)} task(s) found.")

                for task in results:
                    pprint(task)

            elif choice == "4":

                if not project_manager.projects:
                    print("No projects found.")

                for project in project_manager.projects:
                    pprint(project)

            elif choice == "5":

                if not task_manager.tasks:
                    print("No tasks found.")

                for task in task_manager.tasks:
                    pprint(task)

            elif choice == "0":

                print("Exiting application.")
                break

            else:

                print("Invalid menu option.")

        except (ValueError, TypeError) as error:

            print(f"Error: {error}")


if __name__ == "__main__":
    main()
