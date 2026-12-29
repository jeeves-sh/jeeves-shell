---
title: "Start Jeeves project"
hide:
  - toc
---

# :material-rocket-launch: Start Jeeves project

## Context

There were a few alternatives available in May 2023, none of which I 100% liked.

{# todo: describe google Fire as alternative #}

| Project | Language | Last release | Command name | <abbr title="How you define commands and their arguments">Engine for CLI commands</abbr> | <abbr title="Install a package to add commands to a project">Plugin support</abbr> | <abbr title="A task can require that other tasks run first">Dependencies system</abbr> | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [:simple-gnu: GNU Make](https://www.gnu.org/software/make/) | make + bash | | `make` | | :x:{ title="No plugins" } | :white_check_mark:{ title="Tasks can depend on other tasks" } | |
| [:simple-just: just](https://just.systems) | just + shell | 2023-01-25 | `just` | Own syntax, inspired by `make`, with arguments | :x:{ title="No plugins" } | :white_check_mark:{ title="Tasks can depend on other tasks" } | Commands can also be written in other languages, such as Python. |
| [Paver](https://pythonhosted.org/Paver) | python | 2017-12-31 | `paver` | Own syntax with decorators | :x:{ title="No plugins" } | :white_check_mark:{ title="Tasks can depend on other tasks" } | Envelops setuptools and distutils, conflicting with [:simple-poetry: Poetry](https://python-poetry.org). |
| [invoke](https://www.pyinvoke.org) | python | 2023-05-16 | `invoke` | Own syntax with `@task` decorators | | :white_check_mark:{ title="Tasks can depend on other tasks" } | Has tools to define CLI commands (without type hints support though) and calling commands. Subjectively — too much is stuffed into one single package. |
| [scons](https://scons.org) | python | 2023-03-21 | `scons` | No way to define custom commands | | :white_check_mark:{ title="Tasks can depend on other tasks" } | |
| [:fontawesome-brands-github: `basherpm/basher`](https://github.com/basherpm/basher) | bash | | | | | | |
| [:fontawesome-brands-github: `python-manage/manage`](https://github.com/python-manage/manage) | python | 2021-02-07 | `manage` | [Click](https://click.palletsprojects.com) | :x:{ title="No plugins" } | :x:{ title="Commands cannot depend on other commands" } | |
| [:fontawesome-brands-github: `jeeves-sh/jeeves-shell`](https://github.com/jeeves-sh/jeeves-shell) | python | 2023-05-19 | `j` | [:simple-typer: Typer](https://typer.tiangolo.com) | :white_check_mark:{ title="Supports plugins" } | :x:{ title="Commands cannot depend on other commands" } | |

## Decision

Create a new project — the documentation for which you are reading :material-emoticon-happy-outline:
