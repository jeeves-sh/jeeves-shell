---
title: Jeeves package
hide:
  - toc

package: advanced/examples/package

init: advanced/examples/package/__init__.py
test: advanced/examples/package/test.py
lint: advanced/examples/package/lint.py
---

# :material-package-variant: `jeeves` package instead of :simple-python: `jeeves.py` file

You can use a Python package named `jeeves` instead of a [`jeeves.py`](../jeeves-py.md) file.

* It structures the code better if you have many commands,
* You no longer need to [hide](../_hidden.md) the functions of [subcommands](sub-commands.md).

=== "`jeeves/__init__.py`"

    {{ code(page.meta.init, language='python', indent=4, title='jeeves/__init__.py') }}

=== "`jeeves/test.py`"

    {{ code(page.meta.test, language='python', indent=4, title="jeeves/test.py") }}

=== "`jeeves/lint.py`"

    {{ code(page.meta.lint, language='python', indent=4, title="jeeves/lint.py") }}

## Top-level documentation

{{ j(page.meta.package, environment={'JEEVES_DISABLE_PLUGINS': 'true'}) }}

## Command documentation

{{ j(page.meta.package, environment={'JEEVES_DISABLE_PLUGINS': 'true'}, args=['lint']) }}

## Subcommand documentation

{{ j(page.meta.package, environment={'JEEVES_DISABLE_PLUGINS': 'true'}, args=['lint', 'flake8', '--help']) }}

## …and execution

{{ j(page.meta.package, environment={'JEEVES_DISABLE_PLUGINS': 'true'}, args=['lint', 'flake8']) }}
