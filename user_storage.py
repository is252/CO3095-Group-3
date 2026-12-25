
import json
from pathlib import Path

# Location of the user data file
DATA_FILE = Path(__file__).resolve().parent / "data" / "users.json"


def load_users():
    """Load existing registered users."""

    if not DATA_FILE.exists():
        return []

    with DATA_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_users(users):
    """Save registered users to a JSON file."""

    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(users, file, indent=4)
