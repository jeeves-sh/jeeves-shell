---
title: jeeves.py
hello: examples/hello.py
hide:
  - toc
---

# :simple-python: jeeves.py

{# todo: draw a picture where Makefile is crossed away and jeeves.py is shown instead #}

While [:simple-gnu: GNU Make](https://www.gnu.org/software/make/) goals are specified in a file named `Makefile`, Jeeves looks for commands in a file named `jeeves.py` in the current directory.

* A [`jeeves` package](advanced/jeeves-package.md) can replace the file,
* [`JEEVES_ROOT`](reference/environment-variables/JEEVES_ROOT.md) can select another directory.

## Commands

Every Python function in `jeeves.py` is converted into a command, unless its name starts with [an underscore](_hidden.md) or an uppercase letter. Functions that you import into `jeeves.py` become commands too. Use a [`jeeves` package](advanced/jeeves-package.md) to keep them out.

* Docstrings are used as command documentation,
* Command arguments are configured by arguments of respective functions (and their type hints!)

Let's look at a simple Hello World script.

{{ code(page.meta.hello, language='python', title='jeeves.py') }}

Check out how automated documentation works:

{{ j(page.meta.hello, environment={'JEEVES_DISABLE_PLUGINS': 'true'}) }}

Or, for the given command:

{{ j(page.meta.hello, environment={'JEEVES_DISABLE_PLUGINS': 'true'}, args=['hi', '--help']) }}

Let's run it:

{{ j(page.meta.hello, environment={'JEEVES_DISABLE_PLUGINS': 'true'}, args=['hi', 'John']) }}
