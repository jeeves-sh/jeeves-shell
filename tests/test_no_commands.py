from pathlib import Path

import pytest
from rich.text import Text

from jeeves_shell.cli import app


@pytest.fixture(autouse=True)
def directory(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    (tmp_path / 'jeeves.py').touch()
    monkeypatch.setenv('JEEVES_ROOT', str(tmp_path))
    return tmp_path


def _run(command_line: str, monkeypatch: pytest.MonkeyPatch) -> int | str | None:
    monkeypatch.setattr('sys.argv', command_line.split())
    with pytest.raises(SystemExit) as error_info:
        app()

    return error_info.value.code  # noqa: WPS441


@pytest.mark.parametrize(
    'command_line',
    ['j', 'j lint', 'j lint --help', 'j -- lint', 'j --log-level info'],
)
def test_message(
    command_line: str,
    directory: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    # The error panel must not wrap the directory.
    monkeypatch.setenv('COLUMNS', '300')

    assert _run(command_line, monkeypatch) == 1

    captured = capsys.readouterr()
    assert not captured.out
    assert f'No Jeeves commands found in {directory}.' in captured.err
    assert 'change JEEVES_ROOT' in captured.err
    assert 'raceback' not in captured.err


def test_advice_without_jeeves_root(
    directory: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.delenv('JEEVES_ROOT')
    monkeypatch.chdir(directory)

    assert _run('j', monkeypatch) == 1
    assert 'go to a directory' in capsys.readouterr().err


@pytest.mark.parametrize('command_line', ['j --help', 'j --log-level info --help'])
def test_help(
    command_line: str,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    assert not _run(command_line, monkeypatch)

    # Typer colors its output on GitHub Actions.
    help_text = Text.from_ansi(capsys.readouterr().out).plain
    assert '--log-level' in help_text


def test_completion(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.setenv('_J_COMPLETE', 'complete_bash')
    monkeypatch.setenv('COMP_WORDS', 'j ')
    monkeypatch.setenv('COMP_CWORD', '1')

    assert not _run('j', monkeypatch)
    assert not capsys.readouterr().err
