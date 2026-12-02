import FreeSimpleGUI as sg
from functions import get_todos
from printer import generate_pdf

sg.theme("SystemDefault")
layout = [
    [sg.Text("TaskHub — друк списку завдань", font=("Arial", 15, "bold"))],
    [sg.Text("Створіть PDF-звіт зі статусами завдань та QR-кодом.")],
    [sg.Button("Створити PDF", key="-PRINT-"), sg.Button("Вихід")],
    [sg.Text("", key="-STATUS-")],
]
window = sg.Window("TaskHub Printer", layout)
while True:
    event, values = window.read()
    if event in (sg.WIN_CLOSED, "Вихід"):
        break
    if event == "-PRINT-":
        try:
            path = generate_pdf(get_todos())
            window["-STATUS-"].update(f"PDF створено: {path}")
            sg.popup(f"Файл збережено:\n{path}")
        except Exception as error:
            sg.popup_error(f"Помилка створення PDF: {error}")
window.close()
