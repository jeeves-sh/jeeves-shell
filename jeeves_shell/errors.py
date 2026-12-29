import os
import sys
from dataclasses import dataclass
from pathlib import Path

from documented import Documented, DocumentedError
from typer import Typer

from jeeves_shell.root_options import split_log_level


@dataclass
class NoCommandsFound(DocumentedError):
    """
    **No Jeeves commands found** in `{self.directory}`.

    To get some commands, do one of these:

    * {self.directory_advice},
    * add a function to a `jeeves.py` file in this directory,
    * install a Jeeves plugin.
    """

    directory: Path

    @property
    def directory_advice(self) -> str:
        """Explain how to choose another directory."""
        if os.environ.get('JEEVES_ROOT'):
            return 'change `JEEVES_ROOT`, which selects this directory'

        return 'go to a directory that has a `jeeves.py` file'


@dataclass
class PluginConflict(DocumentedError):
    """
    Conflicting plugins detected.

    Multiple plugins are registered at the same mount point.

    Mount point: {self.mount_point}
    Plugins:
    {self.plugin_list}
    """

    mount_point: str
    plugins: list[Typer]

    @property
    def plugin_list(self) -> str:
        """Format plugin list."""
        return '\n'.join(
            f'• {plugin}' for plugin in self.plugins
        )


@dataclass
class UnsuitableRootApp(DocumentedError):
    """
    Typer app wants to be used as root Jeeves app but it has a callback.

    Typer app: {self.app}
    Registered callback: {self.app.registered_callback}

    Unable to assign standard Jeeves callback to the app because it has one.
    """

    app: Typer


class TracebackAdvice(Documented):
    """
    💡 To see Python traceback, use:

    `j --log-level info {self.args}`
    """

    @property
    def args(self) -> str:
        """Format current CLI args without the log level."""
        _log_level, arguments = split_log_level(sys.argv[1:])
        return ' '.join(arguments)
