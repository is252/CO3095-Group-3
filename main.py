from source import backlog

def main_menu():
    """Display the main project management menu."""

    while True:
        print("\n===== PROJECT MANAGEMENT SYSTEM =====")
        print("1. Backlog Management (US21)")
        print("2. Backlog Prioritisation (US22)")
        print("3. Acceptance Criteria (US23)")
        print("4. Exit")

        choice = input("\nSelect an option: ")

        if choice == "1":
            backlog_menu()

        elif choice == "2":
            prioritisation_menu()

        elif choice == "3":
            acceptance_criteria_menu()

        elif choice == "4":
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









if __name__ == "__main__":
    main_menu()