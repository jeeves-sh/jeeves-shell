from typing import Any

import pytest
import typer
from typer.main import TyperGroup, get_command

from jeeves_shell import Jeeves
from jeeves_shell.cli import execute_app

COMMAND_NAME = 'dynamic'


def _dynamic() -> None:
    typer.echo('dynamic ran')


def _callback() -> None:
    """Make the app a group."""


class DynamicGroup(TyperGroup):
    """Group that adds a command without registering it in the app."""

    def __init__(self, **settings: Any) -> None:
        """Add the command to the group itself."""
        super().__init__(**settings)
        dynamic_app = typer.Typer()
        dynamic_app.command(COMMAND_NAME)(_dynamic)
        self.commands[COMMAND_NAME] = get_command(dynamic_app)


def test_custom_group(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    app = Jeeves(cls=DynamicGroup)
    app.callback()(_callback)
    monkeypatch.setattr('sys.argv', ['j', COMMAND_NAME])

    with pytest.raises(SystemExit):
        execute_app(app)

    assert 'dynamic ran' in capsys.readouterr().out
