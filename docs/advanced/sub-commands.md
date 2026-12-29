---
title: Sub-commands
subcommands: advanced/examples/sub-commands.py
hide:
  - toc
---

# :material-submarine: Sub-commands

If `j` exports too many commands, it might make sense to group them into subcommands. This is done by defining [Typer](../typer.md) applications in [jeeves.py](../jeeves-py.md).

{{ code(page.meta.subcommands, language='python', title='jeeves.py') }}

## Top level documentation

{{ j(page.meta.subcommands, environment={'JEEVES_DISABLE_PLUGINS': 'true'}) }}

!!! info "Hidden commands"
    Note that we have to use underscore here, otherwise `def mypy` and other functions will be bound to the top-level `j` command. See [`def _hidden()`](../_hidden.md) for details. See [Jeeves package](jeeves-package.md) to see how to avoid that.

## Sub-command level documentation

{{ j(page.meta.subcommands, environment={'JEEVES_DISABLE_PLUGINS': 'true'}, args=['lint']) }}

## Nested command

{{ j(page.meta.subcommands, environment={'JEEVES_DISABLE_PLUGINS': 'true'}, args=['lint', 'flake8']) }}
