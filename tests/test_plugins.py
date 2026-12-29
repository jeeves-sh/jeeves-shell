from jeeves_shell.plugins import list_installed_plugins


def test_plugins() -> None:
    assert isinstance(list_installed_plugins(), dict)
