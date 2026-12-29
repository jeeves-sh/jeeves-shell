---
title: Use sh for shell combinators
hide:
  - toc
---

# Use `sh` for shell combinators

{# todo: mark sh in green #}
{# todo: import last release date and stars count from GitHub #}

The state of these libraries in December 2022:

| Library | <abbr title="Import shell commands by name: from some_library import ls, ssh, aws">Import hook</abbr> | <abbr title="Convert Python keyword arguments to shell --arguments">Native kwargs</abbr> | <abbr title="A separate exception class for each return code">Return code exceptions</abbr> | <abbr title="Concise functools.partial() support for shell commands">Partial commands</abbr> | <abbr title="Compose subcommands easily, like git fetch">Subcommands</abbr> | <abbr title="Set options, such as the output stream, once for a group of commands">Execution context</abbr> | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [:fontawesome-brands-github: `tomerfiliba/plumbum`](https://github.com/tomerfiliba/plumbum) | :white_check_mark:{ title="Has an import hook" } | :x:{ title="No conversion of keyword arguments" } | :x:{ title="No separate exception classes" } | :white_check_mark:{ title="Supports partial commands" } | :white_check_mark:{ title="Supports subcommands" } | :x:{ title="No execution context" } | Does too much: for example, SSH connectivity, shell coloring, and building of CLI applications. |
| [:fontawesome-brands-github: `amoffat/sh`](https://github.com/amoffat/sh) | :white_check_mark:{ title="Has an import hook" } | :white_check_mark:{ title="Converts keyword arguments" } | :white_check_mark:{ title="Has separate exception classes" } | :white_check_mark:{ title="Supports partial commands" } | :white_check_mark:{ title="Supports subcommands" } | :white_check_mark:{ title="Has an execution context" } | |
| [:fontawesome-brands-github: `aeroxis/sultan`](https://github.com/aeroxis/sultan) | :x:{ title="No import hook" } | | | | | | |
| [:fontawesome-brands-github: `elcaminoreal/seashore`](https://github.com/elcaminoreal/seashore) | :x:{ title="No import hook" } | | | | | | |
| [:fontawesome-brands-github: `dgilland/shelmet`](https://github.com/dgilland/shelmet) | :x:{ title="No import hook" } | | | | | | |

⇐ [Shell in Python](https://lab.abilian.com/Tech/Python/Useful%20Libraries/Shell%20in%20Python/)
{ style="text-align: right" }
