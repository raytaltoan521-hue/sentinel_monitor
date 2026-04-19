import json
import os

def log_to_json(data, filename="logs.json"):
    """Appends a new log entry to the JSON flat-file."""
    logs = []
    
    # If the file already exists, read the existing history first
    if os.path.exists(filename):
        with open(filename, "r") as file:
            try:
                logs = json.load(file)
            except json.JSONDecodeError:
                logs = [] # Start fresh if the file is empty

    # Add the newest log entry
    logs.append(data)

    # Write everything back to the JSON file
    with open(filename, "w") as file:
        json.dump(logs, file, indent=4)