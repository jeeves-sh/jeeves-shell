from collections import defaultdict

import pytest

from jeeves_shell import Jeeves
from jeeves_shell.errors import PluginConflict
from jeeves_shell.plugins import construct_root_app


def test_fallback() -> None:
    assert isinstance(construct_root_app(defaultdict(list)), Jeeves)


def test_root_plugin() -> None:
    plugin = Jeeves()

    assert construct_root_app(defaultdict(list, __root__=[plugin])) is plugin


def test_conflict() -> None:
    with pytest.raises(PluginConflict) as error_info:
        construct_root_app(plugins_by_mount_point=defaultdict(
            list,
            __root__=[Jeeves(), Jeeves()],
        ))

    assert 'Plugins' in str(error_info.value)  # noqa: WPS441
