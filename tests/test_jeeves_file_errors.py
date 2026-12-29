import tempfile
from pathlib import Path

import pytest
from base import environment_from_jeeves_file

from jeeves_shell.discover import retrieve_commands_from_jeeves_file


def test_missing_directory(jeeves_files: Path, random_string: str) -> None:
    assert not list(
        retrieve_commands_from_jeeves_file(
            Path(f'/tmp/random_{random_string}'),
        ),
    )


def test_missing(jeeves_files: Path) -> None:
    with tempfile.TemporaryDirectory() as raw_directory:
        assert not list(
            retrieve_commands_from_jeeves_file(
                # This directory does not exist ⬎
                Path(raw_directory) / 'foo',
            ),
        )


def test_syntax_error(jeeves_files: Path) -> None:
    with environment_from_jeeves_file(
        jeeves_files / 'syntax_error.txt',
    ) as directory, pytest.raises(SyntaxError):
        list(retrieve_commands_from_jeeves_file(directory))


def test_import_error(jeeves_files: Path) -> None:
    with environment_from_jeeves_file(
        jeeves_files / 'import_error.py',
    ) as directory, pytest.raises(ImportError):
        list(retrieve_commands_from_jeeves_file(directory))
