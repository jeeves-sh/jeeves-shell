import pytest
from rich.console import Console

from jeeves_shell.cli import print_unhandled_exception

TERMINAL_WIDTH = 80


@pytest.fixture
def console() -> Console:
    return Console(width=TERMINAL_WIDTH)


def test_message_is_verbatim(
    console: Console,
    capsys: pytest.CaptureFixture[str],
) -> None:
    message = 'pkg/__init__.py [/x] *stars* <tag>'
    print_unhandled_exception(ImportError(message), console=console)

    assert f'ImportError: {message}' in capsys.readouterr().out


@pytest.mark.parametrize(
    'command_line',
    [
        'j lint --fix',
        'j --log-level error lint --fix',
        'j --log-level=error lint --fix',
    ],
)
def test_advice_replaces_log_level(
    command_line: str,
    console: Console,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.setattr('sys.argv', command_line.split())
    print_unhandled_exception(ValueError(), console=console)

    advice = capsys.readouterr().out.splitlines()[-1].rstrip()
    assert advice == 'j --log-level info lint --fix'
