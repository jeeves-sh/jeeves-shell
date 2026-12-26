---
title: "Start Jeeves project"
hide:
  - toc
---

# :rocket: Start Jeeves project

## Context

There are a few alternatives available, none of which I 100% like. 

{# todo: describe google Fire as alternative #}

| Project | Language | Last release | Command name | Engine for CLI commands | Plugin support | Dependencies system | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| GNU Make | make + bash | | `make` | | ❌ | ✔️ | |
| [Paver](https://pythonhosted.org/Paver) | python | 2017-12-31 | `paver` | Own syntax with decorators | ❌ | ✔️ | Envelops setuptools and distutils, conflicting with Poetry. |
| [invoke](https://www.pyinvoke.org) | python | 2023-05-16 | `invoke` | Own syntax with `@task` decorators | | ✔️ | Has tools to define CLI commands (without type hints support though) and calling commands. Subjectively — too much is stuffed into one single package. |
| [scons](https://scons.org) | python | 2023-03-21 | `scons` | No way to define custom commands | | ✔️ | |
| [basher](https://github.com/basherpm/basher) | bash | | | | | | |
| [manage](https://github.com/python-manage/manage) | python | 2021-02-07 | `manage` | [Click](https://click.palletsprojects.com) | ❌ | ❌ | |
| [jeeves](https://github.com/jeeves-sh/jeeves-shell) | python | 2023-05-19 | `j` | [typer](https://tiangolo.com/typer) | ✔️ | ❌ | |

## Decision

Create a new project — the documentation for which you are reading ☺
