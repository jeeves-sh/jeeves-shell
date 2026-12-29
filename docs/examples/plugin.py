import typer

app = typer.Typer(no_args_is_help=True)


@app.command()
def hi(name: str):
    """Greet the user."""
    typer.echo(f'Hi {name}!')


@app.command()
def bye():
    """Bid farewell."""
    typer.echo('Bye!')
