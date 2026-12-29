---
title: Use sh for shell combinators
hide:
  - toc
---

# Use `sh` for shell combinators

{# todo: mark sh in green #}
{# todo: import last release date and stars count from GitHub #}

| Library | Import hook | Native kwargs | Minimalism score | Return code exceptions | Partial commands | Subcommands | Execution context | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [tomerfiliba/plumbum](https://github.com/tomerfiliba/plumbum) | ✔️ | ❌ | 1 | ❌ | ✔️ | ✔️ | ❌ | Does shell coloring and building of CLI applications |
| [amoffat/sh](https://github.com/amoffat/sh) | ✔️ | ✔️ | 3 | ✔️ | ✔️ | ✔️ | ✔️ | |
| [aeroxis/sultan](https://github.com/aeroxis/sultan) | ❌ | | | | | | | |
| [elcaminoreal/seashore](https://github.com/elcaminoreal/seashore) | ❌ | | | | | | | |
| [dgilland/shelmet](https://github.com/dgilland/shelmet) | ❌ | | | | | | | |

* **Import hook:** `from some_library import ls, ssh, aws` is extremely convenient.
* **Native kwargs:** convert Python keyword arguments to shell `--arguments`.
* **Return code exceptions:** separate exception class for each return code.
* **Partial commands:** concise `functools.partial()` support for shell commands.
* **Subcommands:** support to easily compose subcommands like `git fetch`.
* **Execution context:** allows to concisely pipe output for all commands in a group to the same stream, for example, without providing the same set of options to each command.

Derived from [Shell in Python](https://lab.abilian.com/Tech/Python/Useful%20Libraries/Shell%20in%20Python/).
