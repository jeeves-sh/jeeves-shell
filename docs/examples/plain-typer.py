from typer import Typer

app = Typer()


@app.command()
def hi(name: str):
    """Greet the user."""
    print(f'Hello {name}!')


if __name__ == '__main__':
    app()
