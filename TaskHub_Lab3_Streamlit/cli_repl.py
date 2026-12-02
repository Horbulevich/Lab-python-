from functions import get_todos
from printer import generate_pdf

print("TaskHub REPL. Команди: print, exit")
while True:
    command = input("TaskHub> ").strip().lower()
    if command == "print":
        try:
            path = generate_pdf(get_todos())
            print(f"PDF створено: {path}")
        except Exception as error:
            print(f"Помилка: {error}")
    elif command in ("exit", "quit"):
        break
    elif command:
        print("Невідома команда. Доступні: print, exit")
