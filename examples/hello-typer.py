from enum import Enum
from typing import Annotated

import typer


class GreetingStyle(Enum):
    """Style of the greeting."""

    ENGLISH = 'en'
    ITALIAN = 'it'


def hi(
    name: Annotated[
        str,
        typer.Argument(
            help='Name of the one we would like to greet.',
            envvar='NAME_TO_GREET',
        ),
    ],
    style: Annotated[
        GreetingStyle,
        typer.Option(help='Style of the greeting.'),
    ] = GreetingStyle.ENGLISH,
):
    """Greet the user."""
    greeting = {
        GreetingStyle.ENGLISH: 'Hello',
        GreetingStyle.ITALIAN: 'Buongiorno',
    }[style]

    typer.echo(f'{greeting} {name}!')
