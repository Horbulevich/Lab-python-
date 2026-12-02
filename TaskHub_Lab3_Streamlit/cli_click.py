import click
from functions import get_todos
from printer import generate_pdf

@click.group()
def cli():
    """TaskHub - керування завданнями."""

@cli.command("print")
@click.option("--output", "output_path", default="reports/taskhub_tasks.pdf", show_default=True)
def print_command(output_path):
    "Створити PDF зі списком завдань."
    try:
        path = generate_pdf(get_todos(), output_path)
        click.echo(f"PDF створено: {path}")
    except Exception as error:
        raise click.ClickException(str(error))

if __name__ == "__main__":
    cli()
