---
title: "Shell Commands with sh"
sample: examples/shell.py
hide:
  - toc
---

# :material-bash: Shell Commands with `sh`

`make` is an orchestrator — it doesn't do much work itself, it calls other commands which do the work. That's what we recommend doing with `jeeves` as well. Among numerous ways to call other programs from Python we recommend a library named, quite concisely, `sh`: [:fontawesome-brands-github: `amoffat/sh`](https://github.com/amoffat/sh).

!!! info "Installation"
    `sh` is an optional dependency. Install it with `jeeves-shell[all]`. It works on Linux & macOS, but not on Windows.

!!! info "Alternatives"
    See [shell combinators](project/decisions/shell-combinators.md) to check out other available tools.

{# fixme: rendering `shell-combinators` will render the table inline — not the link to the page. #}

[![sh logo](https://github.com/amoffat/sh/blob/db126f2eec64b8c0b26e557908c296cd159f900a/images/logo-230.png?raw=true)](https://github.com/amoffat/sh)

Here is a simple example. It needs `pip` in the project environment; `uv` does not install it there, so run `uv add --dev pip` first.

{{ code(page.meta.sample, language='python', title='jeeves.py', annotations=["Equivalent to: `pip freeze | grep pytest-`"]) }}

Shall we execute it?

{{ j(page.meta.sample, args=['list-pytest-plugins']) }}

`sh` lets you call shell commands with concise & readable Python syntax. See [:material-book-open-variant: the package docs](https://sh.readthedocs.io/en/latest/) for more detail.
