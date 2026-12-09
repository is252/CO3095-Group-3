#US21-BacklogManagement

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

    # Generate a unique ID for the new item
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



#To view backlog items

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
        print("-------------------------")





#Testing

if __name__ == "__main__":

    while True:
        print("\n===== PRODUCT BACKLOG MANAGEMENT =====")
        print("1. Add a backlog item")
        print("2. View backlog")
        print("3. Exit")

        choice = input("Select an option: ")

        if choice == "1":
            add_backlog_item()

        elif choice == "2":
            view_backlog()

        elif choice == "3":
            print("Exiting backlog management.")
            break

        else:
            print("Invalid choice. Please try again.")
