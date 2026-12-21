
from source.project import Project
from source.task import Task
from source.milestone import Milestone
from pprint import pprint

#creating shared lists
tasks = []
team_members = []
milestones = []

#creating the objects
project_manager = Project(tasks=tasks, milestones = milestones)

task_manager = Task(
    tasks=tasks,
    team_members=team_members,
    projects=project_manager.projects
)

milestone_manager = Milestone(
    projects=project_manager.projects,
    milestones=milestones
)


def main():

    while True:

        print("\nSOFTWARE PROJECT MANAGEMENT TOOL")
        print("====================================")

        print("\nPROJECT MANAGEMENT")
        print("1. Create Project")
        print("2. Update Project")
        print("3. Archive Project")
        print("4. Delete Project")
        print("5. View All Projects")

        print("\nTASK MANAGEMENT")
        print("6. Create Task")
        print("7. Assign Task")
        print("8. Update Task Status")
        print("9. Search Tasks")
        print("10. View All Tasks")
        print("11. Detect Overdue Tasks")
        print("12. Create Subtask")
        print("13. Update Subtask")

        print("\nMILESTONE MANAGEMENT")
        print("14. Create Milestone")
        print("15. Update Milestone Status")
        print("16. View All Milestones")

        print("\n0. Exit")

        choice = input("Enter your choice: ").strip()

        try:

            #US03 - project creation
            if choice == "1":

                print("\nCREATE PROJECT")

                name = input("Project name: ")

                budget = float(input("Project budget: "))

                start_date = input("Start date (DD/MM/YYYY): ")

                end_date = input("End date (DD/MM/YYYY): ")

                priority = input(
                    "Priority (Low/Medium/High): "
                ).strip().title()

                project = project_manager.create_project(
                    name,
                    budget,
                    start_date,
                    end_date,
                    priority
                )

                print("\nProject created successfully.")
                pprint(project)

            #US04 - updating a project
            elif choice == "2":

                print("\nUPDATE PROJECT")

                if not project_manager.projects:
                    print("No projects available.")
                    continue

                for project in project_manager.projects:
                    print(project["project_id"], project["name"])

                project_id = int(input("Enter project ID: "))

                print("Leave a field blank to keep its current value.")

                name = input("New project name: ").strip() or None

                budget_input = input("New budget: ").strip()

                if budget_input:
                    budget = float(budget_input)
                else:
                    budget = None

                start_date = input(
                    "New start date (DD/MM/YYYY): "
                ).strip() or None

                end_date = input(
                    "New end date (DD/MM/YYYY): "
                ).strip() or None

                priority = input(
                    "New priority (Low/Medium/High): "
                ).strip().title() or None

                project_manager.update_project(
                    project_id,
                    name,
                    budget,
                    start_date,
                    end_date,
                    priority
                )

                print("\nProject updated successfully.")

            #US04 - archiving a project
            elif choice == "3":

                print("\nARCHIVE PROJECT")

                if not project_manager.projects:
                    print("No projects available.")
                    continue

                for project in project_manager.projects:
                    print(
                        project["project_id"],
                        project["name"],
                        project["status"]
                    )

                project_id = int(input("Enter project ID: "))

                project_manager.archive_project(project_id)

                print("\nProject archived successfully.")

            #US04 - deleting a project
            elif choice == "4":

                print("\nDELETE PROJECT")

                if not project_manager.projects:
                    print("No projects available.")
                    continue

                for project in project_manager.projects:
                    print(
                        project["project_id"],
                        project["name"],
                        project["status"]
                    )

                project_id = int(input("Enter project ID: "))

                project_manager.delete_project(project_id)

                print("\nProject deleted successfully.")

            #displaying all projects
            elif choice == "5":

                print("\nALL PROJECTS")

                if not project_manager.projects:
                    print("No projects available.")

                else:

                    for project in project_manager.projects:
                        pprint(project)
                        print()

            #US07 - task creation
            elif choice == "6":

                print("\nCREATE TASK")

                if not project_manager.projects:
                    print("No projects available.")
                    continue

                for project in project_manager.projects:
                    print(project["project_id"], project["name"])

                project_id = int(input("Enter project ID: "))

                name = input("Task name: ")

                description = input("Task description: ")

                priority = input(
                    "Priority (Low/Medium/High): "
                ).strip().title()

                deadline = input("Deadline (DD/MM/YYYY): ")

                estimated_hours = float(
                    input("Estimated hours: ")
                )

                #getting the required skills
                skills_input = input(
                    "Required skills (separated by commas or leave blank): "
                ).strip()

                required_skills = []

                if skills_input:

                    for skill in skills_input.split(","):
                        required_skills.append(skill.strip())

                #getting the task dependencies
                dependencies_input = input(
                    "Dependency IDs (separated by commas or leave blank): "
                ).strip()

                dependencies = []

                if dependencies_input:

                    for dependency in dependencies_input.split(","):
                        dependencies.append(int(dependency.strip()))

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

            #US08 - task assignment
            elif choice == "7":

                print("\nASSIGN TASK")

                if not task_manager.tasks:
                    print("No tasks available.")
                    continue

                if not team_members:
                    print("No team members available.")
                    continue

                print("\nAvailable tasks:")

                for task in task_manager.tasks:
                    print(
                        task["task_id"],
                        task["name"],
                        task["status"]
                    )

                print("\nAvailable team members:")

                for member in team_members:
                    pprint(member)

                task_id = int(input("Enter task ID: "))

                member_id = int(input("Enter team member ID: "))

                task = task_manager.assign_task(
                    task_id,
                    member_id
                )

                print("\nTask assigned successfully.")
                pprint(task)

            #US09 - task status management
            elif choice == "8":

                print("\nUPDATE TASK STATUS")

                if not task_manager.tasks:
                    print("No tasks available.")
                    continue

                for task in task_manager.tasks:
                    print(
                        task["task_id"],
                        task["name"],
                        task["status"]
                    )

                task_id = int(input("Enter task ID: "))

                print("\nAvailable statuses:")
                print("To Do")
                print("In Progress")
                print("Completed")

                new_status = input("Enter new status: ").strip()

                task = task_manager.update_task_status(
                    task_id,
                    new_status
                )

                print("\nTask status updated successfully.")
                pprint(task)

            #US10 - task search
            elif choice == "9":

                print("\nSEARCH TASKS")

                print("Leave a field blank to skip the filter.")

                keyword = input("Search keyword: ").strip() or None

                priority = input(
                    "Priority (Low/Medium/High): "
                ).strip().title() or None

                status = input(
                    "Status (To Do/In Progress/Completed): "
                ).strip() or None

                member_input = input(
                    "Assigned member ID: "
                ).strip()

                if member_input:
                    assigned_member = int(member_input)
                else:
                    assigned_member = None

                deadline = input(
                    "Deadline (DD/MM/YYYY): "
                ).strip() or None

                print("\nAvailable sorting fields:")
                print("name")
                print("priority")
                print("status")
                print("deadline")
                print("estimated_hours")

                sort_by = input("Sort by: ").strip() or None

                descending_input = input(
                    "Descending order? (y/n): "
                ).strip().lower()

                descending = descending_input == "y"

                results = task_manager.search_tasks(
                    keyword=keyword,
                    priority=priority,
                    status=status,
                    assigned_member=assigned_member,
                    deadline=deadline,
                    sort_by=sort_by,
                    descending=descending
                )

                if not results:
                    print("\nNo matching tasks found.")

                else:

                    print("\nNumber of matching tasks:", len(results))

                    for task in results:
                        pprint(task)
                        print()

            #displaying all tasks
            elif choice == "10":

                print("\nALL TASKS")

                if not task_manager.tasks:
                    print("No tasks available.")

                else:

                    for task in task_manager.tasks:
                        pprint(task)
                        print()

            #US12 - overdue task detection
            elif choice == "11":

                print("\nOVERDUE TASKS")

                overdue_tasks = task_manager.detect_overdue_tasks()

                if not overdue_tasks:
                    print("No overdue tasks found.")

                else:

                    print("Number of overdue tasks:", len(overdue_tasks))

                    for task in overdue_tasks:
                        pprint(task)
                        print()

            #US24 - subtask creation
            elif choice == "12":

                print("\nCREATE SUBTASK")

                if not task_manager.tasks:
                    print("No parent tasks available.")
                    continue

                #displaying the available parent tasks
                for task in task_manager.tasks:
                    print(task["task_id"], task["name"])

                parent_task_id = int(
                    input("Enter parent task ID: ")
                )

                name = input("Subtask name: ")

                description = input("Subtask description: ")

                subtask = task_manager.create_subtask(
                    parent_task_id,
                    name,
                    description
                )

                print("\nSubtask created successfully.")
                pprint(subtask)

            #US24 - updating a subtask
            elif choice == "13":

                print("\nUPDATE SUBTASK")

                if not task_manager.tasks:
                    print("No parent tasks available.")
                    continue

                #displaying parent tasks and their subtasks
                for task in task_manager.tasks:

                    print(
                        "\nParent task:",
                        task["task_id"],
                        task["name"]
                    )

                    for subtask in task.get("subtasks", []):
                        pprint(subtask)

                parent_task_id = int(
                    input("Enter parent task ID: ")
                )

                subtask_id = int(
                    input("Enter subtask ID: ")
                )

                print("Leave a field blank to keep its current value.")

                name = input(
                    "New subtask name: "
                ).strip() or None

                description = input(
                    "New description: "
                ).strip() or None

                status = input(
                    "New status (To Do/In Progress/Completed): "
                ).strip() or None

                subtask = task_manager.update_subtask(
                    parent_task_id,
                    subtask_id,
                    name,
                    description,
                    status
                )

                print("\nSubtask updated successfully.")
                pprint(subtask)

            #US29 - milestone creation
            elif choice == "14":

                print("\nCREATE MILESTONE")

                if not project_manager.projects:
                    print("No projects available.")
                    continue

                #displaying the available projects
                for project in project_manager.projects:

                    print(
                        project["project_id"],
                        project["name"],
                        project["start_date"],
                        project["end_date"]
                    )

                project_id = int(input("Enter project ID: "))

                name = input("Milestone name: ")

                description = input("Milestone description: ")

                target_date = input("Target date (DD/MM/YYYY): ")

                milestone = milestone_manager.create_milestone(
                    project_id,
                    name,
                    description,
                    target_date
                )

                print("\nMilestone created successfully.")
                pprint(milestone)

            #US29 - milestone status management
            elif choice == "15":

                print("\nUPDATE MILESTONE STATUS")

                if not milestone_manager.milestones:
                    print("No milestones available.")
                    continue

                #displaying the available milestones
                for milestone in milestone_manager.milestones:

                    print(
                        milestone["milestone_id"],
                        milestone["name"],
                        milestone["status"]
                    )

                milestone_id = int(
                    input("Enter milestone ID: ")
                )

                print("\nAvailable statuses:")
                print("To Do")
                print("In Progress")
                print("Completed")

                new_status = input("Enter new status: ").strip()

                milestone = milestone_manager.update_milestone_status(
                    milestone_id,
                    new_status
                )

                print("\nMilestone status updated successfully.")
                pprint(milestone)

            #displaying all milestones
            elif choice == "16":

                print("\nALL MILESTONES")

                if not milestone_manager.milestones:
                    print("No milestones available.")

                else:

                    for milestone in milestone_manager.milestones:
                        pprint(milestone)
                        print()

            #exiting the application
            elif choice == "0":

                print("\nExiting the application.")
                break

            else:

                print("\nInvalid choice. Please try again.")

        #displaying validation errors
        except (ValueError, TypeError) as error:

            print("\nError:", error)


if __name__ == "__main__":
    main()
