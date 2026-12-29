from argparse import REMAINDER, ArgumentParser


def split_log_level(arguments: list[str]) -> tuple[str | None, list[str]]:
    """
    Separate `--log-level`, if it precedes the command, from other arguments.

    Typer cannot do this while `jeeves.py` is not loaded.
    """
    parser = ArgumentParser(add_help=False, allow_abbrev=False)
    parser.add_argument('--log-level', nargs='?')
    parser.add_argument('command', nargs=REMAINDER)

    options, unknown_options = parser.parse_known_args(arguments)
    return options.log_level, [*unknown_options, *options.command]
