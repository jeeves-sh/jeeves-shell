import pytest

from jeeves_shell import Jeeves
from jeeves_shell.cli import execute_app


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
