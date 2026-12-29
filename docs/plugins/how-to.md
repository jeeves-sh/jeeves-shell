---
title: Your new jeeves-super-plugin
plugin: examples/plugin.py
---

# :fontawesome-solid-plug-circle-plus: Your new `jeeves-super-plugin`

You need [:simple-uv: uv](https://docs.astral.sh/uv/) & [:simple-python: Python](https://www.python.org) 3.11 or later.

## Create a package

```shell
uv init --lib jeeves-super-plugin
cd jeeves-super-plugin
uv add 'jeeves-shell[all]'
```

Run the commands below in this directory too.

## Write the commands

Replace the contents of this file with a [Typer](../typer.md) app:

{{ code(page.meta.plugin, language='python', title='src/jeeves_super_plugin/__init__.py') }}

## Register the plugin

Add an entry point, so that Jeeves can find the app:

```toml title="pyproject.toml"
[project.entry-points.jeeves]
super-plugin = "jeeves_super_plugin:app"
```

## Run it

```shell
uv run j super-plugin
```

You should see `hi` and `bye` as available commands.

## Use it in another project

In the directory of a project next to `jeeves-super-plugin`:

```shell
uv add --dev --editable ../jeeves-super-plugin
uv run j super-plugin hi John
```

With `--editable`, that project uses your changes to the plugin immediately.

## Special plugin name: `__root__`

Use `__root__` instead of `super-plugin` as the entry point name:

```toml title="pyproject.toml"
[project.entry-points.jeeves]
__root__ = "jeeves_super_plugin:app"
```

This will mean that your plugin _replaces_ the default root Jeeves app, and your commands will be available as

* `j hi` instead of `j super-plugin hi`
* `j bye` instead of `j super-plugin bye`.

This is useful for plugins like `jeeves-yeti-pyproject`, to make the commands you very often use, like `lint`, faster to type.

A project can have only one `__root__` plugin, and its app must not have a [callback](https://typer.tiangolo.com/tutorial/commands/callback/).
