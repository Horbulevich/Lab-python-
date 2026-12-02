import os
import shutil
import functions
import core

def load_tasks():
    os.makedirs("data", exist_ok=True)
    if not os.path.exists(functions.FILEPATH):
        functions.write_todos([])
    return functions.get_todos()

def save_tasks(todos):
    functions.write_todos(todos)

def add_task(todos, text, deadline=""):
    ok, message = core.add_todo(todos, text, deadline)
    if ok:
        save_tasks(todos)
    return ok, message

def edit_task(todos, index, text, deadline=""):
    ok, message = core.edit_todo(todos, index, text, deadline)
    if ok:
        save_tasks(todos)
    return ok, message

def toggle_task(todos, index):
    ok, message = core.complete_todo(todos, index)
    if ok:
        save_tasks(todos)
    return ok, message

def remove_task(todos, index):
    ok, message = core.delete_todo(todos, index)
    if ok:
        save_tasks(todos)
    return ok, message

def clear_all(todos):
    core.clear_todos(todos)
    save_tasks(todos)

def create_backup():
    if not os.path.exists(functions.FILEPATH):
        functions.write_todos([])
    shutil.copy(functions.FILEPATH, "data/todos_backup.json")
    return "Резервну копію створено: data/todos_backup.json"


def count_todos(todos):
    """Повертає загальну кількість, виконані та активні завдання."""
    return core.count_todos(todos)


def print_tasks(todos, output_path="reports/taskhub_tasks.pdf"):
    from printer import generate_pdf
    return generate_pdf(todos, output_path)
