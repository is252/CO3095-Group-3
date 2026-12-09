import json
import os

BACKLOG_FILE = "backlog.json"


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


def view_backlog():
    """Display all items currently in the product backlog."""
    backlog = load_backlog()

    print("\n--- Product Backlog ---")

    if not backlog:
        print("The backlog is currently empty.")
        return

    for item in backlog:
        print("\nID:", item["id"])
        print("Title:", item["title"])
        print("Type:", item["type"])
        print("Description:", item["description"])
        print("Priority:", item.get("priority", "Not assigned"))
        print("-------------------------")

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




if __name__ == "__main__":
    while True:
        print("\n===== BACKLOG PRIORITISATION =====")
        print("1. View all backlog items")
        print("2. Set or change item priority")
        print("3. View prioritised backlog")
        print("4. Exit")

        choice = input("\nSelect an option: ")

        if choice == "1":
            view_backlog()
        elif choice == "2":
            set_priority()
        elif choice == "3":
            view_prioritised_backlog()
        elif choice == "4":
            print("Exiting backlog prioritisation.")
            break
        else:
            print("Invalid choice. Please try again.")

