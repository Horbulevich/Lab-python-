import argparse
from functions import get_todos
from printer import generate_pdf

parser = argparse.ArgumentParser(description="TaskHub CLI")
subparsers = parser.add_subparsers(dest="command", required=True)
print_parser = subparsers.add_parser("print", help="Створити PDF зі списком завдань")
print_parser.add_argument("-o", "--output", default="reports/taskhub_tasks.pdf", help="Шлях до PDF-файлу")
args = parser.parse_args()

if args.command == "print":
    try:
        print("PDF створено:", generate_pdf(get_todos(), args.output))
    except Exception as error:
        parser.error(str(error))
