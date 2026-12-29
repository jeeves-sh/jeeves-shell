import logging
import os
import string
import types
from collections.abc import Iterable
from pathlib import Path
from typing import Annotated

from typer import Option, Typer

from jeeves_shell.errors import UnsuitableRootApp
from jeeves_shell.import_by_path import import_by_path
from jeeves_shell.jeeves import Jeeves, LogLevel
from jeeves_shell.plugins import construct_app_from_plugins

logger = logging.getLogger('jeeves')


LogLevelOption = Annotated[LogLevel, Option(help='Logging level.')]


def _is_name_suitable(name: str) -> bool:
    return not name.startswith(('_', *string.ascii_uppercase))


def _import_jeeves_module(directory: Path) -> types.ModuleType | None:
    try:
        return import_by_path(path=directory)

    except ImportError as err:    # pragma: nocover
        # We could not import something.
        if err.name == 'jeeves':
            # We couldn't import jeeves module. We can skip that.
            logger.debug('Module not found: %s', err)
            return None

        # Something that `jeeves` module is importing can't be imported, that is
        # a problem.
        raise


def retrieve_commands_from_jeeves_file(
    directory: Path,
) -> Iterable[tuple[str, types.FunctionType | Typer]]:
    """Convert directory path → sequence of commands & subcommands."""
    if not directory.exists():
        return

    jeeves_module = _import_jeeves_module(directory)
    if jeeves_module is None:    # pragma: nocover
        return

    for name, command in vars(jeeves_module).items():  # noqa: WPS421
        if not _is_name_suitable(name):
            continue

        if isinstance(command, (types.FunctionType, Typer)):
            yield name, command


def _augment_app_with_jeeves_file(
    app: Jeeves,
    path: Path,
) -> Jeeves:      # pragma: nocover
    commands = retrieve_commands_from_jeeves_file(path)
    for name, command in commands:
        if isinstance(command, Typer):
            app.add_typer(typer_instance=command, name=name)
        else:
            app.command()(command)

    return app


def _configure_callback(app: Jeeves) -> Jeeves:
    def _root_app_callback(   # noqa: WPS430
        log_level: LogLevelOption = LogLevel.ERROR,
    ) -> None:   # pragma: nocover
        app.log_level = log_level
        logging.basicConfig(
            level={
                LogLevel.ERROR: logging.ERROR,
                LogLevel.INFO: logging.INFO,
                LogLevel.DEBUG: logging.DEBUG,
            }[log_level],
        )

    if app.registered_callback is not None:  # pragma: nocover
        raise UnsuitableRootApp(app=app)

    app.callback()(_root_app_callback)
    return app


def construct_app(current_directory: Path | None = None) -> Jeeves:
    """Discover plugins and construct a Typer app."""
    if current_directory is None:       # pragma: no cover
        if directory_from_environment := os.environ.get('JEEVES_ROOT'):
            current_directory = Path(directory_from_environment)
        else:
            current_directory = Path.cwd()

    app = construct_app_from_plugins()
    app = _configure_callback(app)
    return _augment_app_with_jeeves_file(app=app, path=current_directory)
