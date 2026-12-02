import typer
from functions import get_todos
from printer import generate_pdf

app = typer.Typer(help="TaskHub - керування завданнями")

@app.callback()
def main():
    pass

@app.command("print")
def print_tasks(output: str = typer.Option("reports/taskhub_tasks.pdf", "--output", "-o")):
    """Створити PDF зі списком завдань."""
    try:
        path = generate_pdf(get_todos(), output)
        typer.echo(f"PDF створено: {path}")
    except Exception as error:
        raise typer.BadParameter(str(error))

if __name__ == "__main__":
    app()
