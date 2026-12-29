---
title: Pretty output with rich
hello_rich: examples/hello-rich.py
hide:
  - toc
---

{# todo: Document alternatives to rich such as colorama, maybe reuse my old table from yeti.sh #}

# :material-looks: Pretty output with `rich`

[:fontawesome-brands-github: `textualize/rich`](https://github.com/textualize/rich) is a modern library for formatting shell output that we recommend using with `jeeves`.

!!! success "Installation"
    `rich` is a dependency of `jeeves-shell`, so you already have it.

![Rich Logo](https://github.com/textualize/rich/raw/main/imgs/logo.svg)

{# todo: Vendor Rich logo instead of hot linking it #}

## Rich example

{{ code(page.meta.hello_rich, language='python', title='jeeves.py') }}

⇒

{{ j(page.meta.hello_rich, environment={'JEEVES_DISABLE_PLUGINS': 'true'}, args=['hi', 'John']) }}

In a terminal, `John` is <span style="color: red">red</span>.
