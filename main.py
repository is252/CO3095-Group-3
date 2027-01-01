from source import backlog
from source.bug import Bug
from source.test_result import TestResult
from source.project import Project

bug_manager = Bug()
test_result_manager = TestResult()
project_manager = Project()

def main_menu():
    """Display the main project management menu."""

    while True:
        print("\n===== PROJECT MANAGEMENT SYSTEM =====")
        print("1. Backlog Management (US21)")
        print("2. Backlog Prioritisation (US22)")
        print("3. Acceptance Criteria (US23)")
        print("4. Bug Reporting (US19)")
        print("5. Test Result Tracking (US25)")
        print("6. Bookmarks (US31)")
        print("7. Project History (US35)")
        print("8. Exit")

        choice = input("\nSelect an option: ")

        if choice == "1":
            backlog_menu()

        elif choice == "2":
            prioritisation_menu()

        elif choice == "3":
            acceptance_criteria_menu()

        elif choice == "4":
            bug_reporting_menu()

        elif choice == "5":
            test_result_menu()

        elif choice == "6":
            bookmarks_menu()

        elif choice == "7":
            project_history_menu()

        elif choice == "8":
            print("Exiting Project Management System.")
            break

        else:
            print("Invalid choice. Please try again.")

def backlog_menu():
    """Menu for US21 - Backlog Management."""

    while True:
        print("\n===== BACKLOG MANAGEMENT =====")
        print("1. Add a backlog item")
        print("2. View backlog")
        print("3. Return to main menu")

        choice = input("\nSelect an option: ")

        if choice == "1":
            backlog.add_backlog_item()

        elif choice == "2":
            backlog.view_backlog()

        elif choice == "3":
            break

        else:
            print("Invalid choice. Please try again.")

def prioritisation_menu():
    """Menu for US22 - Backlog Prioritisation."""

    while True:
        print("\n===== BACKLOG PRIORITISATION =====")
        print("1. View all backlog items")
        print("2. Set or change item priority")
        print("3. View prioritised backlog")
        print("4. Return to main menu")

        choice = input("\nSelect an option: ")

        if choice == "1":
            backlog.view_backlog()

        elif choice == "2":
            backlog.set_priority()

        elif choice == "3":
            backlog.view_prioritised_backlog()

        elif choice == "4":
            break

        else:
            print("Invalid choice. Please try again.")

def acceptance_criteria_menu():
    """Menu for US23 - Acceptance Criteria."""

    while True:
        print("\n===== ACCEPTANCE CRITERIA MANAGEMENT =====")
        print("1. Add acceptance criteria")
        print("2. View acceptance criteria")
        print("3. Return to main menu")

        choice = input("\nSelect an option: ")

        if choice == "1":
            backlog.add_acceptance_criteria()

        elif choice == "2":
            backlog.view_acceptance_criteria()

        elif choice == "3":
            break

        else:
            print("Invalid choice. Please try again.")



def bug_reporting_menu():
    """Menu for US19 - Bug Reporting."""

    while True:
        print("\n===== BUG REPORTING =====")
        print("1. Report a bug")
        print("2. View all reported bugs")
        print("3. Find a bug by ID")
        print("4. Assign or update bug severity")
        print("5. Return to main menu")

        choice = input("\nSelect an option: ")

        if choice == "1":
            title = input("Enter bug title: ")
            description = input("Enter bug description: ")

            try:
                project_id = int(input("Enter project ID: "))

                bug = bug_manager.report_bug(
                    title, description, project_id
                )

                print(f"Bug reported successfully! Bug ID: {bug['bug_id']}")

            except ValueError as error:
                print(f"Error: {error}")

        elif choice == "2":
            bugs = bug_manager.get_all_bugs()

            if not bugs:
                print("No bugs have been reported.")

            else:
                for bug in bugs:
                    print(f"\nBug ID: {bug['bug_id']}")
                    print(f"Title: {bug['title']}")
                    print(f"Description: {bug['description']}")
                    print(f"Project ID: {bug['project_id']}")

        elif choice == "3":
            try:
                bug_id = int(input("Enter bug ID: "))
                bug = bug_manager.get_bug(bug_id)

                print(f"\nBug ID: {bug['bug_id']}")
                print(f"Title: {bug['title']}")
                print(f"Description: {bug['description']}")
                print(f"Project ID: {bug['project_id']}")

            except ValueError as error:
                print(f"Error: {error}")

        elif choice == "4":
            try:
                bug_id = int(input("Enter the bug ID: "))
                severity = input(
                    "Enter severity (Critical, High, Medium, Low): "
                )

                bug = bug_manager.set_severity(bug_id, severity)

                print(
                    f"Bug {bug_id} severity successfully set to "
                    f"{bug['severity']}."
                )

            except ValueError as error:
                print(f"Error: {error}")

        elif choice == "5":
            break

        else:
            print("Invalid choice. Please try again.")


def test_result_menu():
    """Menu for US25 - Test Result Tracking."""

    while True:
        print("\n===== TEST RESULT TRACKING =====")
        print("1. Record a test result")
        print("2. View all test results")
        print("3. Find a test result by ID")
        print("4. Update a test result")
        print("5. Return to main menu")

        choice = input("\nSelect an option: ")

        if choice == "1":
            try:
                task_id = int(input("Enter task ID: "))
                test_id = input("Enter test identifier: ")
                outcome = input("Enter outcome (Passed, Failed, Skipped): ")

                result = test_result_manager.record_result(
                    task_id, test_id, outcome
                )

                print(f"Test result recorded! Result ID: {result['result_id']}")

            except ValueError as error:
                print(f"Error: {error}")

        elif choice == "2":
            results = test_result_manager.get_all_results()

            if not results:
                print("No test results have been recorded.")
            else:
                for result in results:
                    print(f"\nResult ID: {result['result_id']}")
                    print(f"Task ID: {result['task_id']}")
                    print(f"Test ID: {result['test_id']}")
                    print(f"Outcome: {result['outcome']}")

        elif choice == "3":
            try:
                result_id = int(input("Enter result ID: "))
                result = test_result_manager.get_result(result_id)

                print(f"\nResult ID: {result['result_id']}")
                print(f"Task ID: {result['task_id']}")
                print(f"Test ID: {result['test_id']}")
                print(f"Outcome: {result['outcome']}")

            except ValueError as error:
                print(f"Error: {error}")

        elif choice == "4":
            try:
                result_id = int(input("Enter result ID to update: "))
                task_id = int(input("Enter task ID: "))
                test_id = input("Enter test identifier: ")
                outcome = input("Enter outcome (Passed, Failed, Skipped): ")

                result = test_result_manager.update_result(
                    result_id, task_id, test_id, outcome
                )

                print(f"Test result {result_id} updated successfully!")

            except ValueError as error:
                print(f"Error: {error}")

        elif choice == "5":
            break

        else:
            print("Invalid choice. Please try again.")


def bookmarks_menu():
    """Menu for US31 - Bookmarks."""

    while True:
        print("\n===== BOOKMARK MANAGEMENT =====")
        print("1. Create a project")
        print("2. Bookmark a project")
        print("3. View bookmarked projects")
        print("4. Remove a bookmark")
        print("5. Return to main menu")

        choice = input("\nSelect an option: ")

        if choice == "1":
            try:
                name = input("Enter project name: ")
                budget = float(input("Enter project budget: "))
                start_date = input("Enter start date (YYYY-MM-DD): ")
                end_date = input("Enter end date (YYYY-MM-DD): ")
                priority = input("Enter priority (High, Medium, Low): ")

                project = project_manager.create_project(
                    name, budget, start_date, end_date, priority
                )

                print("Project created successfully!")
                print(f"Project ID: {project['project_id']}")

            except (ValueError, KeyError, TypeError) as error:
                print(f"Error: {error}")

        elif choice == "2":
            try:
                project_id = int(input("Enter project ID to bookmark: "))
                project_manager.add_bookmark(project_id)
                print("Project bookmarked successfully!")

            except ValueError as error:
                print(f"Error: {error}")

        elif choice == "3":
            bookmarks = project_manager.get_bookmarks()

            if not bookmarks:
                print("No bookmarked projects found.")

            else:
                for project in bookmarks:
                    print(f"\nProject ID: {project['project_id']}")
                    print(f"Name: {project['name']}")

        elif choice == "4":
            try:
                project_id = int(input("Enter project ID to remove: "))
                project_manager.remove_bookmark(project_id)
                print("Bookmark removed successfully!")

            except ValueError as error:
                print(f"Error: {error}")

        elif choice == "5":
            break

        else:
            print("Invalid choice. Please try again.")


def project_history_menu():
    while True:
        print("\n--- Project History ---")
        print("1. View project history")
        print("2. Return to main menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            try:
                project_id = int(input("Enter project ID: "))

                history = project_manager.get_project_history(project_id)

                if not history:
                    print("No history found for this project.")
                else:
                    print(f"\nHistory for Project {project_id}:")

                    for entry in history:
                        print(f"Action: {entry['action']}")
                        print(f"Date: {entry['date']}")
                        print(f"Responsible user: {entry['user']}")
                        print("--------------------")

            except ValueError:
                print("Please enter a valid project ID.")

        elif choice == "2":
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main_menu()