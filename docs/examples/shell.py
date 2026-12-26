import typer
from sh import grep, pip


def list_pytest_plugins():
    """List installed plugins for pytest."""
    typer.echo(
        grep( # (1)!
            'pytest-',
            _in=pip.freeze(),
        ),
    )
