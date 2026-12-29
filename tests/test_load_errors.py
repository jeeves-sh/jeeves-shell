from collections.abc import Generator
from pathlib import Path

import pytest
from base import environment_from_jeeves_file

from jeeves_shell.cli import app


@pytest.fixture(params=['syntax_error.txt', 'import_error.py'])
def broken_directory(
    request: pytest.FixtureRequest,
    jeeves_files: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> Generator[None]:
    with environment_from_jeeves_file(jeeves_files / request.param) as directory:
        monkeypatch.setenv('JEEVES_ROOT', str(directory))
        yield


@pytest.mark.usefixtures('broken_directory')
@pytest.mark.parametrize(
    'command_line',
    [
        'j',
        'j foo',
        'j info',
        'j --log-level error foo',
        'j --log-level info --log-level error foo',
        'j foo --log-level info',
    ],
)
def test_short_error(
    command_line: str,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.setattr('sys.argv', command_line.split())

    with pytest.raises(SystemExit) as error_info:
        app()

    captured = capsys.readouterr()
    assert error_info.value.code == 1  # noqa: WPS441
    assert not captured.out
    assert 'Error:' in captured.err
    assert '--log-level info' in captured.err
    assert 'Traceback (most recent call last)' not in captured.err


@pytest.mark.usefixtures('broken_directory')
@pytest.mark.parametrize(
    'command_line',
    [
        'j --log-level info foo',
        'j --log-level=debug foo',
        'j --log-level error --log-level info foo',
    ],
)
def test_traceback_on_request(
    command_line: str,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.setattr('sys.argv', command_line.split())

    with pytest.raises((SyntaxError, ImportError)):
        app()

    assert not capsys.readouterr().err
