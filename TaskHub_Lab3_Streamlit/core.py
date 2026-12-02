from datetime import datetime

def add_todo(todos, text, deadline=""):
    text, deadline = text.strip(), deadline.strip()
    if not text:
        return False, "Введіть назву завдання."
    if any(t["text"].lower() == text.lower() for t in todos):
        return False, "Таке завдання вже існує."
    if deadline:
        try:
            datetime.strptime(deadline, "%Y-%m-%d")
        except ValueError:
            return False, "Дата має бути у форматі РРРР-ММ-ДД."
    todos.append({"text": text, "completed": False, "deadline": deadline})
    return True, "Завдання додано."

def edit_todo(todos, number, new_text, deadline=""):
    new_text, deadline = new_text.strip(), deadline.strip()
    if number < 0 or number >= len(todos):
        return False, "Спочатку виберіть завдання."
    if not new_text:
        return False, "Назва завдання не може бути порожньою."
    if any(i != number and t["text"].lower() == new_text.lower() for i, t in enumerate(todos)):
        return False, "Завдання з такою назвою вже існує."
    if deadline:
        try:
            datetime.strptime(deadline, "%Y-%m-%d")
        except ValueError:
            return False, "Дата має бути у форматі РРРР-ММ-ДД."
    todos[number]["text"], todos[number]["deadline"] = new_text, deadline
    return True, "Зміни збережено."

def complete_todo(todos, number):
    if number < 0 or number >= len(todos):
        return False, "Спочатку виберіть завдання."
    todos[number]["completed"] = not todos[number]["completed"]
    return True, "Статус завдання змінено."

def delete_todo(todos, number):
    if number < 0 or number >= len(todos):
        return False, "Спочатку виберіть завдання."
    todos.pop(number)
    return True, "Завдання видалено."

def clear_todos(todos):
    todos.clear()

def count_todos(todos):
    done = sum(1 for t in todos if t["completed"])
    return len(todos), done, len(todos) - done
