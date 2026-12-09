import json
import os

CRITERIA_FILE = "acceptance_criteria.json"


def load_criteria():
    if not os.path.exists(CRITERIA_FILE):
        return {}

    with open(CRITERIA_FILE, "r") as file:
        return json.load(file)


def save_criteria(criteria):
    #save to JSON
    with open(CRITERIA_FILE, "w") as file:
        json.dump(criteria, file, indent=4)

def add_acceptance_criteria():
    #add to user story
    criteria = load_criteria()

    story_id = input("\nEnter the user story ID (e.g. US01): ").strip().upper()

    if not story_id:
        print("User story ID cannot be empty.")
        return

    print("\nEnter acceptance criteria.")
    print("Type 'done' when you have finished.")

    if story_id not in criteria:
        criteria[story_id] = []

    while True:
        new_criterion = input("\nEnter a criterion: ").strip()

        if new_criterion.lower() == "done":
            break

        if not new_criterion:
            print("Acceptance criteria cannot be empty.")
            continue

        criteria[story_id].append(new_criterion)

    save_criteria(criteria)

    print("\nAcceptance criteria saved successfully!")


def view_acceptance_criteria():
    criteria = load_criteria()

    story_id = input("\nEnter the user story ID (e.g. US01): ").strip().upper()

    if story_id not in criteria or not criteria[story_id]:
        print("\nNo acceptance criteria found for this user story.")
        return

    print("\n--- Acceptance Criteria for", story_id, "---")

    for number, criterion in enumerate(criteria[story_id], start=1):
        print(f"{number}. {criterion}")



if __name__ == "__main__":
    while True:
        print("\n===== ACCEPTANCE CRITERIA MANAGEMENT =====")
        print("1. Add acceptance criteria")
        print("2. View acceptance criteria")
        print("3. Exit")

        choice = input("\nSelect an option: ")

        if choice == "1":
            add_acceptance_criteria()
        elif choice == "2":
            view_acceptance_criteria()
        elif choice == "3":
            print("Exiting acceptance criteria management.")
            break
        else:
            print("Invalid choice. Please try again.")