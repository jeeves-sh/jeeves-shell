import os
from collections import defaultdict
from importlib.metadata import entry_points
from typing import cast

import funcy
from typer import Typer

from jeeves_shell.errors import PluginConflict
from jeeves_shell.jeeves import Jeeves

PluginsByMountPoint = defaultdict[str, list[Typer]]


def list_installed_plugins() -> PluginsByMountPoint:
    """Find installed plugins."""
    if os.getenv('JEEVES_DISABLE_PLUGINS'):  # pragma: nocover
        return defaultdict(list)

    plugins = [
        (entry_point.name, entry_point.load())
        for entry_point in entry_points(group='jeeves')
    ]

    return funcy.group_values(plugins)


def _single_plugin(mount_point: str, plugins: list[Typer]) -> Typer:
    """Return the only plugin at the mount point."""
    if len(plugins) > 1:
        raise PluginConflict(mount_point=mount_point, plugins=plugins)

    return plugins[0]


def construct_root_app(plugins_by_mount_point: PluginsByMountPoint) -> Jeeves:
    """Construct root Typer app for Jeeves."""
    root_app_plugins = plugins_by_mount_point.pop('__root__', [])
    if not root_app_plugins:
        return Jeeves(no_args_is_help=True)

    return cast(Jeeves, _single_plugin('__root__', root_app_plugins))


def construct_app_from_plugins() -> Jeeves:   # pragma: nocover
    """Mount installed plugins on the root app."""
    plugins_by_mount_point = list_installed_plugins()

    root_app = construct_root_app(plugins_by_mount_point)

    for name, plugins in plugins_by_mount_point.items():
        root_app.add_typer(
            typer_instance=_single_plugin(name, plugins),
            name=name,
        )

    return root_app
