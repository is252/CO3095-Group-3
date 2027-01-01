import json
import os

# Store backlog items (us21 and us22)
BACKLOG_FILE = "backlog.json"

# Store acceptance criteria (us23)
CRITERIA_FILE = "acceptance_criteria.json"

# US21 - Backlog Management
# Shared functions used by US21 and US22

def load_backlog():
    """Load existing backlog items from the JSON file."""

    if not os.path.exists(BACKLOG_FILE):
        return []

    with open(BACKLOG_FILE, "r") as file:
        return json.load(file)


def save_backlog(backlog):
    """Save backlog items to the JSON file."""

    with open(BACKLOG_FILE, "w") as file:
        json.dump(backlog, file, indent=4)


def add_backlog_item():
    """Add a new feature request or bug to the product backlog."""

    backlog = load_backlog()

    print("\n--- Add Backlog Item ---")
    print("1. Feature Request")
    print("2. Bug")

    choice = input("Select item type (1 or 2): ")

    if choice == "1":
        item_type = "Feature Request"
    elif choice == "2":
        item_type = "Bug"
    else:
        print("Invalid choice. Please select 1 or 2.")
        return

    title = input("Enter item title: ")
    description = input("Enter item description: ")

    if not title.strip() or not description.strip():
        print("Title and description cannot be empty.")
        return

    if backlog:
        item_id = max(item["id"] for item in backlog) + 1
    else:
        item_id = 1

    new_item = {
        "id": item_id,
        "type": item_type,
        "title": title,
        "description": description
    }

    backlog.append(new_item)
    save_backlog(backlog)

    print("\nBacklog item added successfully!")


def view_backlog():
    """Display all items currently in the product backlog."""

    backlog = load_backlog()

    print("\n--- Product Backlog ---")

    if not backlog:
        print("The backlog is currently empty.")
        return

    for item in backlog:
        print("\nID:", item["id"])
        print("Type:", item["type"])
        print("Title:", item["title"])
        print("Description:", item["description"])
        print("Priority:", item.get("priority", "Not assigned"))
        print("-------------------------")


# US22 - Backlog Prioritisation

def set_priority():
    """Assign or change the priority of a backlog item."""

    backlog = load_backlog()

    if not backlog:
        print("\nThe backlog is currently empty.")
        return

    view_backlog()

    try:
        item_id = int(input("\nEnter the ID of the item you want to prioritise: "))
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return

    selected_item = None

    for item in backlog:
        if item["id"] == item_id:
            selected_item = item
            break

    if selected_item is None:
        print("Backlog item not found.")
        return

    print("\nSelect a priority:")
    print("1. High")
    print("2. Medium")
    print("3. Low")

    priority = input("Enter priority (1, 2 or 3): ")

    if priority not in ["1", "2", "3"]:
        print("Invalid priority. Please select 1, 2 or 3.")
        return

    selected_item["priority"] = int(priority)

    save_backlog(backlog)

    print("\nPriority updated successfully!")


def view_prioritised_backlog():
    """Display backlog items in order of priority."""

    backlog = load_backlog()

    print("\n--- Prioritised Product Backlog ---")

    if not backlog:
        print("The backlog is currently empty.")
        return

    prioritised_items = sorted(
        backlog,
        key=lambda item: item.get("priority", 4)
    )

    for item in prioritised_items:
        priority = item.get("priority", "Not assigned")

        if priority == 1:
            priority_name = "High"
        elif priority == 2:
            priority_name = "Medium"
        elif priority == 3:
            priority_name = "Low"
        else:
            priority_name = "Not assigned"

        print("\nID:", item["id"])
        print("Title:", item["title"])
        print("Type:", item["type"])
        print("Priority:", priority_name)
        print("-------------------------")


# US23 - Acceptance Criteria

def load_criteria():
    """Load existing acceptance criteria from the JSON file."""

    if not os.path.exists(CRITERIA_FILE):
        return {}

    with open(CRITERIA_FILE, "r") as file:
        return json.load(file)


def save_criteria(criteria):
    """Save acceptance criteria to the JSON file."""

    with open(CRITERIA_FILE, "w") as file:
        json.dump(criteria, file, indent=4)


def add_acceptance_criteria():
    """Add acceptance criteria to a user story."""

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
    """Display acceptance criteria for a selected user story."""

    criteria = load_criteria()

    story_id = input("\nEnter the user story ID (e.g. US01): ").strip().upper()

    if story_id not in criteria or not criteria[story_id]:
        print("\nNo acceptance criteria found for this user story.")
        return

    print("\n--- Acceptance Criteria for", story_id, "---")

    for number, criterion in enumerate(criteria[story_id], start=1):
        print(f"{number}. {criterion}")