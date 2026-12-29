import logging
import sys

from rich.console import Console
from rich.errors import NotRenderableError
from rich.panel import Panel
from rich.text import Text
from typer import Context
from typer.main import get_group

from jeeves_shell.discover import construct_app, root_directory
from jeeves_shell.errors import NoCommandsFound, TracebackAdvice
from jeeves_shell.jeeves import Jeeves, LogLevel
from jeeves_shell.root_options import is_command_expected, split_log_level

logger = logging.getLogger('jeeves')


def _has_commands(typer_app: Jeeves) -> bool:
    if typer_app.registered_commands or typer_app.registered_groups:
        return True

    # A `__root__` plugin can use a custom group class that adds commands.
    group = get_group(typer_app)
    return bool(group.list_commands(Context(group)))


def execute_app(typer_app: Jeeves) -> None:
    """Run the app, unless it needs a command and has none."""
    if is_command_expected(sys.argv[1:]) and not _has_commands(typer_app):
        raise NoCommandsFound(directory=root_directory())

    return typer_app()


def print_unhandled_exception(err: Exception, console: Console) -> None:
    """Print unhandled exception as an error message."""
    try:
        # Exceptions with `__rich__`, like `DocumentedError`, render themselves.
        console.print(Panel(err, style='red'))  # ty: ignore[invalid-argument-type]
    except NotRenderableError:
        error_class = Text(type(err).__name__, style='bold')
        message = Text.assemble(error_class, f': {err}')
        console.print(Panel(message, style='red'))

    console.print(TracebackAdvice())


def _construct_app_or_exit() -> Jeeves:
    """Construct the app; if `jeeves.py` or a plugin fails to load, exit."""
    try:
        return construct_app()
    except Exception as err:
        log_level, _arguments = split_log_level(sys.argv[1:])
        if log_level in {LogLevel.INFO.value, LogLevel.DEBUG.value}:
            raise

        print_unhandled_exception(err, console=Console(stderr=True))
        sys.exit(1)


def app() -> None:    # pragma: no cover
    """Construct and return Typer app."""
    typer_app = _construct_app_or_exit()
    try:
        return execute_app(typer_app)

    except NoCommandsFound as err:
        Console(stderr=True).print(Panel(err, style='red'))
        sys.exit(1)

    except Exception as err:
        if typer_app.log_level == LogLevel.ERROR:
            print_unhandled_exception(err, console=Console())
            sys.exit(1)

        else:
            raise


if __name__ == '__main__':    # pragma: no cover
    app()
