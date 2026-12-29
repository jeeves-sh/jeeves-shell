from pathlib import Path

import funcy
from base import environment_from_jeeves_file, environment_from_jeeves_package
from typer import Typer

from jeeves_shell.discover import retrieve_commands_from_jeeves_file


def test_missing_file(jeeves_files: Path, random_string: str) -> None:
    with environment_from_jeeves_file(jeeves_files / 'empty.py') as directory:
        names_and_commands = list(
            retrieve_commands_from_jeeves_file(directory=directory),
        )
        assert not list(names_and_commands)


def test_empty(jeeves_files: Path) -> None:
    with environment_from_jeeves_file(jeeves_files / 'empty.py') as directory:
        names_and_commands = list(retrieve_commands_from_jeeves_file(directory))
        assert len(names_and_commands) == 0, names_and_commands


def test_single(jeeves_files: Path) -> None:
    with environment_from_jeeves_file(jeeves_files / 'single.py') as directory:
        name, _command = funcy.first(
            retrieve_commands_from_jeeves_file(directory),
        )

        assert name == 'foo'


def test_sub_app(jeeves_files: Path) -> None:
    with environment_from_jeeves_file(jeeves_files / 'sub_app.py') as directory:
        command_by_name = dict(retrieve_commands_from_jeeves_file(directory))

        assert set(command_by_name.keys()) == {'build', 'lint'}

        sub_command = command_by_name['build']
        assert isinstance(sub_command, Typer)
        assert {
            command.name for command in sub_command.registered_commands
        } == {'all', 'python', 'rust'}


def test_multiple(jeeves_files: Path) -> None:
    with environment_from_jeeves_file(
        jeeves_files / 'multiple.py',
    ) as directory:
        command_names = list(
            map(
                funcy.first,
                retrieve_commands_from_jeeves_file(directory),
            ),
        )

    assert command_names == ['foo', 'boo']


def test_package(jeeves_files: Path) -> None:
    with environment_from_jeeves_package(
        jeeves_files / 'package',
    ) as directory:
        command_names = set(
            map(
                funcy.first,
                retrieve_commands_from_jeeves_file(directory),
            ),
        )

        assert command_names == {'lint', 'test'}
