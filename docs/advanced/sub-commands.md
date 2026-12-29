---
title: Subcommands
subcommands: advanced/examples/sub-commands.py
hide:
  - toc
---

# :material-submarine: Subcommands

If `j` has too many commands, group them into subcommands: define [Typer](../typer.md) applications in [`jeeves.py`](../jeeves-py.md).

{{ code(page.meta.subcommands, language='python', title='jeeves.py') }}

## Top-level documentation

{{ j(page.meta.subcommands, environment={'JEEVES_DISABLE_PLUGINS': 'true'}) }}

!!! info "Hidden commands"
    The function names start with [an underscore](../_hidden.md). Without it, `mypy` and the other functions would also become top-level commands. A [`jeeves` package](jeeves-package.md) does not need these underscores.

## Subcommand documentation

{{ j(page.meta.subcommands, environment={'JEEVES_DISABLE_PLUGINS': 'true'}, args=['lint']) }}

## Nested command

{{ j(page.meta.subcommands, environment={'JEEVES_DISABLE_PLUGINS': 'true'}, args=['lint', 'flake8']) }}
