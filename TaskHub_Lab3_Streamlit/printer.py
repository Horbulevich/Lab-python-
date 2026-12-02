"""Сервіс формування PDF-звіту зі списком завдань TaskHub."""
import os
import tempfile
from datetime import datetime

import pandas as pd
import qrcode
from fpdf import FPDF

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FONT_PATH = os.path.join(BASE_DIR, "assets", "DejaVuSans.ttf")


def generate_pdf(todos, output_path="reports/taskhub_tasks.pdf"):
    """Створює PDF зі списком завдань, статусами та QR-кодом."""
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)

    # pandas формує таблицю даних, які будуть перенесені до PDF.
    rows = []
    for number, todo in enumerate(todos, start=1):
        rows.append({
            "№": number,
            "Завдання": todo.get("text", ""),
            "Статус": "Виконано" if todo.get("completed") else "Активне",
            "Термін": todo.get("deadline") or "Не вказано",
        })
    table = pd.DataFrame(rows, columns=["№", "Завдання", "Статус", "Термін"])

    pdf = FPDF(orientation="L", unit="mm", format="A4")
    pdf.set_auto_page_break(auto=True, margin=18)
    pdf.add_page()
    pdf.add_font("DejaVu", "", FONT_PATH)
    pdf.add_font("DejaVu", "B", FONT_PATH)

    pdf.set_font("DejaVu", "B", 17)
    pdf.cell(0, 12, "TaskHub - список завдань", ln=True, align="C")
    pdf.set_font("DejaVu", "", 10)
    pdf.cell(0, 8, "Дата створення: " + datetime.now().strftime("%d.%m.%Y %H:%M"), ln=True)
    pdf.ln(4)

    # Заголовок таблиці.
    widths = [15, 145, 45, 55]
    headers = ["№", "Завдання", "Статус", "Термін"]
    pdf.set_font("DejaVu", "B", 10)
    for header, width in zip(headers, widths):
        pdf.cell(width, 9, header, border=1, align="C")
    pdf.ln()

    pdf.set_font("DejaVu", "", 9)
    if table.empty:
        pdf.cell(sum(widths), 10, "Список завдань порожній", border=1, align="C")
        pdf.ln()
    else:
        for _, row in table.iterrows():
            values = [str(row["№"]), str(row["Завдання"]), str(row["Статус"]), str(row["Термін"])]
            # Для довгих назв завдань переносимо рядок у межах комірки.
            x, y = pdf.get_x(), pdf.get_y()
            row_height = max(9, 5 * (len(values[1]) // 65 + 1))
            for value, width in zip(values, widths):
                pdf.rect(x, y, width, row_height)
                pdf.set_xy(x + 1, y + 1)
                pdf.multi_cell(width - 2, 5, value)
                x += width
                pdf.set_xy(x, y)
            pdf.set_xy(pdf.l_margin, y + row_height)

    done = sum(1 for todo in todos if todo.get("completed"))
    active = len(todos) - done
    pdf.ln(5)
    pdf.set_font("DejaVu", "B", 10)
    pdf.cell(0, 8, f"Усього: {len(todos)} | Виконано: {done} | Активні: {active}", ln=True)

    # QR-код містить короткий текстовий підсумок звіту.
    qr_text = f"TaskHub report. Total: {len(todos)}; completed: {done}; active: {active}."
    qr = qrcode.make(qr_text)
    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as temp_file:
        qr_path = temp_file.name
    try:
        qr.save(qr_path)
        pdf.ln(2)
        pdf.image(qr_path, x=pdf.l_margin, y=pdf.get_y(), w=28, h=28)
        pdf.set_xy(pdf.l_margin + 32, pdf.get_y() + 8)
        pdf.set_font("DejaVu", "", 9)
        pdf.cell(0, 8, "QR-код: коротка інформація про звіт", ln=True)
        pdf.output(output_path)
    finally:
        if os.path.exists(qr_path):
            os.remove(qr_path)

    return output_path
