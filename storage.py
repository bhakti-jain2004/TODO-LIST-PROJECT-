# storage.py
import json

FILENAME = "tasks.json"

def save_tasks(tasks):
    """Save tasks to a JSON file."""
    with open(FILENAME, "w") as f:
        json.dump(tasks, f, indent=4)

def load_tasks():
    """Load tasks from the JSON file (if it exists)."""
    try:
        with open(FILENAME, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
