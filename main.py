
from source import backlog
from source.bug import Bug
from source.budget import Budget


bug_manager = Bug()
budget_manager = Budget()


def main_menu():
    """Display the main project management menu."""

    while True:
        print("\n===== PROJECT MANAGEMENT SYSTEM =====")
        print("1. Backlog Management")
        print("2. Backlog Prioritisation")
        print("3. Acceptance Criteria")
        print("4. Bug Reporting")
        print("5. Budget Management")
        print("6. Exit")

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
            budget_menu()

        elif choice == "6":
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
    """Menu for US19 and US20 - Bug Reporting and Severity."""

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

                print(
                    f"Bug reported successfully! Bug ID: {bug['bug_id']}"
                )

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
                    print(f"Severity: {bug.get('severity', 'Not assigned')}")

        elif choice == "3":
            try:
                bug_id = int(input("Enter bug ID: "))
                bug = bug_manager.get_bug(bug_id)

                print(f"\nBug ID: {bug['bug_id']}")
                print(f"Title: {bug['title']}")
                print(f"Description: {bug['description']}")
                print(f"Project ID: {bug['project_id']}")
                print(f"Severity: {bug.get('severity', 'Not assigned')}")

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


def budget_menu():
    """Menu for US15 - Budget Management."""

    while True:
        print("\n===== BUDGET MANAGEMENT =====")
        print("1. Set or update project budget")
        print("2. Record or update project expenditure")
        print("3. View project budget information")
        print("4. Return to main menu")

        choice = input("\nSelect an option: ")

        if choice == "1":
            try:
                project_id = int(input("Enter project ID: "))
                amount = float(input("Enter allocated budget (£): "))

                budget = budget_manager.set_budget(project_id, amount)

                print("\nBudget successfully recorded!")
                print(
                    f"Project ID: {budget['project_id']}"
                )
                print(
                    f"Allocated budget: £{budget['allocated_budget']:.2f}"
                )

            except ValueError as error:
                print(f"Error: {error}")

        elif choice == "2":
            try:
                project_id = int(input("Enter project ID: "))
                amount = float(input("Enter project expenditure (£): "))

                budget = budget_manager.set_expenditure(
                    project_id, amount
                )

                print("\nExpenditure successfully recorded!")
                print(
                    f"Project ID: {budget['project_id']}"
                )
                print(
                    f"Total expenditure: £{budget['expenditure']:.2f}"
                )

            except ValueError as error:
                print(f"Error: {error}")

        elif choice == "3":
            try:
                project_id = int(input("Enter project ID: "))

                budget = budget_manager.get_budget(project_id)
                remaining = budget_manager.get_remaining_budget(project_id)
                over_budget = budget_manager.is_over_budget(project_id)

                print("\n===== PROJECT BUDGET INFORMATION =====")
                print(f"Project ID: {budget['project_id']}")
                print(
                    f"Allocated budget: "
                    f"£{budget['allocated_budget']:.2f}"
                )
                print(
                    f"Expenditure: £{budget['expenditure']:.2f}"
                )
                print(f"Remaining budget: £{remaining:.2f}")

                if over_budget:
                    print(
                        f"WARNING: Project is over budget by "
                        f"£{abs(remaining):.2f}!"
                    )
                else:
                    print("Project is within its allocated budget.")

            except ValueError as error:
                print(f"Error: {error}")

        elif choice == "4":
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main_menu()
