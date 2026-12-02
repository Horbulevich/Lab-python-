TaskHub — лабораторна робота №3 (WEB) та залікова робота QUIZ

Основна WEB-частина:
app.py — головна сторінка Streamlit;
pages/ — сторінки списку, додавання, редагування та друку PDF;
web/controller.py — контролер;
core.py — основні операції зі списком;
functions.py — читання та запис JSON;
data/todos.json — збереження завдань.

Сервіс Printer:
printer.py — створює PDF, використовує fpdf2, qrcode та pandas;
assets/DejaVuSans.ttf — шрифт для коректного відображення українського тексту;
reports/ — папка для готових PDF-файлів.

Встановлення бібліотек:
python -m pip install -r requirements.txt

WEB:
python -m streamlit run app.py
Після запуску відкрийте сторінку «Друк PDF» у меню зліва.

CLI — REPL:
python cli_repl.py
Після появи TaskHub> введіть print. Для виходу введіть exit.

CLI — argparse:
python cli_argparse.py print
Або з іншим шляхом: python cli_argparse.py print --output reports/my_tasks.pdf

CLI — click:
python cli_click.py print
Або: python cli_click.py print --output reports/my_tasks.pdf

CLI — typer:
python cli_typer.py print
Або: python cli_typer.py print --output reports/my_tasks.pdf

GUI:
python gui_print.py
Натисніть кнопку «Створити PDF».

PDF містить список завдань, їхні статуси, терміни, підсумкову кількість і QR-код.
Усі інтерфейси читають один файл data/todos.json.

Виправлення: назви сторінок тепер задаються через st.navigation, тому не залежать від кодування назв файлів.
