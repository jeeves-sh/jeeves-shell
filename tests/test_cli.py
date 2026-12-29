from pathlib import Path

import pytest
from base import environment_from_jeeves_file

from jeeves_shell import Jeeves
from jeeves_shell.cli import execute_app
from jeeves_shell.discover import construct_app
from jeeves_shell.errors import NoCommandsFound


def test_execute_empty_app() -> None:
    app = Jeeves()

    with pytest.raises(NoCommandsFound):
        execute_app(app)


def test_execute_non_empty_app(jeeves_files: Path) -> None:
    with environment_from_jeeves_file(jeeves_files / 'empty.py') as directory:
        app = construct_app(directory)

    with pytest.raises(SystemExit):
        execute_app(app)


def _failing_command() -> None:
    raise RuntimeError('real bug in command')


def test_command_runtime_error_propagates(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    app = Jeeves()
    app.command()(_failing_command)

    monkeypatch.setattr('sys.argv', ['j'])

    with pytest.raises(RuntimeError, match='real bug in command'):
        execute_app(app)
