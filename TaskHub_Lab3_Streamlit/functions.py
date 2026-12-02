import json
import os

FILEPATH = os.path.join("data", "todos.json")

def get_todos():
    if not os.path.exists(FILEPATH):
        return []
    try:
        with open(FILEPATH, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []

def write_todos(todos):
    os.makedirs(os.path.dirname(FILEPATH), exist_ok=True)
    with open(FILEPATH, "w", encoding="utf-8") as file:
        json.dump(todos, file, ensure_ascii=False, indent=4)
